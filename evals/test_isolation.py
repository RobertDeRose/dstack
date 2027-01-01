"""Exercise the evaluation guard with disposable repositories and CLI evidence."""

import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import interview
import isolation as guard


class Isolation(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.base = Path(temp.name).resolve()
        self.repo = self.base / "project"
        self.repo.mkdir()
        self.home = self.base / "home"
        self.profile = self.home / ".codex"
        self.profile.mkdir(parents=True)
        self.env = guard.environment(self.home, os.environ["PATH"])
        subprocess.run(["git", "init", "-q"], cwd=self.repo, env=self.env, check=True)

    def test_fresh_checkout_and_resume(self):
        check = lambda: guard.check_workspace(self.repo, self.env)
        check()
        (self.base / "AGENTS.md").write_text("unrelated instructions")
        self.assertRaises(guard.Contaminated, check)
        (self.base / "AGENTS.md").unlink()
        (self.repo / ".claude").mkdir()
        self.assertRaises(guard.Contaminated, check)

    def test_workflow_is_pinned_and_absent_from_control(self):
        tree = self.repo / ".workflow"
        tree.mkdir()
        skill = tree / "SKILL.md"
        skill.write_text("first")
        pin = guard.fingerprint(tree)
        self.assertRaises(guard.Contaminated, guard.check_workspace, self.repo, self.env)
        guard.check_workspace(self.repo, self.env, pin)
        skill.write_text("second")
        self.assertRaises(guard.Contaminated, guard.check_workspace, self.repo, self.env, pin)
        skill.unlink()
        skill.symlink_to(self.repo)
        self.assertRaises(guard.Contaminated, guard.fingerprint, tree)

    def skill_session(self, engine, *, plain=False):
        tree = self.repo / ".workflow"
        path = tree / "skills" / "shared" / "SKILL.md"
        pin = None
        if not plain:
            path.parent.mkdir(parents=True)
            path.write_bytes(b"Keep this behavior.\r\nCheck the output.\r\n")
            pin = guard.fingerprint(tree)
        session = self.base / "session"
        turn = session / "turn-0"
        turn.mkdir(parents=True)
        (session / "workspace").write_text(str(self.repo))
        (session / "sid").write_text("id")
        (turn / "prompt").write_text("test")
        (turn / "command.json").write_text(json.dumps(guard.command(engine, turn, "id", "model", False)))

        def verify(*events):
            (turn / "events.jsonl").write_text("".join(json.dumps(event) + "\n" for event in events))
            with patch.object(guard, "verify_turn", return_value={}):
                return guard.verify_session(session, engine, "model", ["test"], pin, required_skills=["shared"])

        return path, verify

    def test_codex_skill_evidence_comes_from_output(self):
        path, verify = self.skill_session("codex")
        direct = ".workflow/skills/shared/SKILL.md"
        command = 's=.workflow/skills/shared; cat "$s"/*.md; git status --short'
        output = subprocess.check_output(["sh", "-c", command], cwd=self.repo, env=self.env).decode()

        def event(**changes):
            item = {"type": "command_execution", "command": command, "exit_code": 0, "aggregated_output": output}
            return {"type": "item.completed", "item": dict(item, **changes)}

        self.assertEqual(verify(event())["skills"], ["shared"])
        self.assertEqual(verify(event(aggregated_output=output.replace("\r\n", "\r")))["skills"], ["shared"])
        self.assertEqual(verify(event(aggregated_output="one\n" + output + "two\n"))["skills"], ["shared"])
        for change in [
            {"aggregated_output": output.splitlines()[0]},
            {"aggregated_output": "# " + output},
            {"aggregated_output": path.read_text().rstrip() + " modified"},
            {"command": "echo " + direct, "aggregated_output": direct},
            {"command": "cat " + direct, "exit_code": 1},
            {"aggregated_output": None},
            {"type": "agent_message"},
            {"command": command + "; cat /global/AGENTS.md"},
            {"command": "ls ~/.claude/skills; " + command},
        ]:
            with self.subTest(change=change):
                self.assertRaises(guard.Contaminated, verify, event(**change))
        path.write_text("Changed after the run")
        self.assertRaises(guard.Contaminated, verify, event())

    def test_claude_skill_evidence_needs_a_matching_successful_read(self):
        path, verify = self.skill_session("claude")
        tool = {"type": "tool_use", "name": "Read", "id": "id", "input": {"file_path": str(path)}}
        call = {"type": "assistant", "message": {"content": [tool]}}
        lines = path.read_text().splitlines()
        numbered = "\n".join(f"{i}\t{line}" for i, line in enumerate(lines, 1))

        def result(tool_use_id="id", is_error=False, content=numbered):
            part = {"type": "tool_result", "tool_use_id": tool_use_id, "content": content, "is_error": is_error}
            return {"type": "user", "message": {"content": [part]}}

        self.assertEqual(verify(call, result())["skills"], ["shared"])
        self.assertEqual(verify(call, result(content=path.read_text()))["skills"], ["shared"])
        for altered in [
            "99\tKeep this behavior.\n42\tCheck the output.",
            "1\tKeep this behavior.\nCheck the output.",
        ]:
            with self.subTest(altered=altered):
                self.assertRaises(guard.Contaminated, verify, call, result(content=altered))
        self.assertRaises(guard.Contaminated, verify, call, result("other"))
        self.assertRaises(guard.Contaminated, verify, call, result(is_error=True))
        self.assertRaises(guard.Contaminated, verify, result(), call)
        message = {"type": "user", "message": {"content": path.read_text()}}
        self.assertRaises(guard.Contaminated, verify, message, call)

        call["message"]["content"][0] = dict(tool, name="Bash", input={"command": "cat *.md"})
        reply = result()
        parts = reply["message"]["content"][0]
        parts["content"] = [{"type": "text", "text": path.read_text()}]
        self.assertEqual(verify(message, call, reply)["skills"], ["shared"])
        parts["content"] = [{"type": "text", "text": line} for line in lines]
        self.assertRaises(guard.Contaminated, verify, call, reply)

    def test_claude_search_checks_include_explicit_paths(self):
        path, verify = self.skill_session("claude")
        read = {"type": "tool_use", "name": "Read", "id": "one", "input": {"file_path": str(path)}}
        result = {"type": "tool_result", "tool_use_id": "one", "content": path.read_text()}
        reply = {"type": "user", "message": {"content": [result]}}
        for name, args in [
            ("Grep", {"pattern": "test", "path": "/global/.claude/skills/"}),
            ("Glob", {"pattern": "*", "path": "/global/.agents/skills"}),
            ("Glob", {"pattern": "/global/.codex/hooks/*"}),
            ("Glob", {"path": "/global/.claude", "pattern": "skills/*/SKILL.md"}),
        ]:
            search = {"type": "tool_use", "name": name, "id": "two", "input": args}
            call = {"type": "assistant", "message": {"content": [read, search]}}
            with self.subTest(tool=search):
                self.assertRaises(guard.Contaminated, verify, call, reply)

    def test_plain_glob_distinguishes_workflow_tree_from_filenames(self):
        _, verify = self.skill_session("claude", plain=True)

        def search(pattern):
            tool = {"type": "tool_use", "name": "Glob", "id": "id", "input": {"pattern": pattern}}
            return {"type": "assistant", "message": {"content": [tool]}}

        self.assertEqual(verify(search("**/*.workflow.yml"))["skills"], [])
        self.assertRaises(guard.Contaminated, verify, search("**/.workflow/skills/*"))

    def test_git_and_environment(self):
        with patch.dict(os.environ, {"BEADS_DIR": "wrong", "CODEX_HOME": "wrong", "GIT_DIR": "wrong"}):
            env = guard.environment(self.home, os.environ["PATH"])
        for name in ("BEADS_DIR", "GIT_DIR", "CODEX_HOME"):
            self.assertNotIn(name, env)
        env["GIT_CONFIG_VALUE_0"] = "local-hooks"
        self.assertRaises(guard.Contaminated, guard.check_workspace, self.repo, env)

    def test_profile_sources(self):
        guard.check_profile(self.home)
        for filename in ("hooks.json", "AGENTS.md", "config.toml", "skills"):
            with self.subTest(filename=filename):
                file = self.profile / filename
                file.touch()
                self.assertRaises(guard.Contaminated, guard.check_profile, self.home)
                file.unlink()

    def test_codex_history(self):
        def message(role, text):
            return {
                "type": "response_item",
                "payload": {"type": "message", "role": role, "content": [{"text": text}]},
            }

        log = self.base / "rollout.jsonl"
        tools = [{"name": n} for n in ("exec", "wait", "request_user_input_async", "send_message_to_user_async")]
        context = {
            "type": "turn_context",
            "payload": {
                "model": "model",
                "effort": "medium",
                "cwd": str(self.repo),
                "sandbox_policy": {"type": "workspace-write"},
            },
        }
        good = [
            {
                "type": "session_meta",
                "payload": {
                    "id": "id",
                    "cwd": str(self.repo),
                    "cli_version": "1",
                    "source": "exec",
                    "thread_source": "user",
                    "base_instructions": {"text": "host"},
                },
            },
            {
                "type": "response_item",
                "payload": {
                    "type": "additional_tools",
                    "tools": [
                        {"name": "functions", "tools": tools},
                        {"name": "clock", "tools": [{"name": "sleep"}]},
                    ],
                },
            },
            context,
            message("user", "plan"),
            context,
            message("user", "approve"),
        ]

        def verify(items):
            log.write_text("".join(json.dumps(item) + "\n" for item in items))
            return guard.check_codex(log, self.repo, "id", ["plan", "approve"], "model", "medium")

        self.assertEqual(verify(good)["prompts"], 2)
        self.assertRaises(guard.Contaminated, verify, good[:-1])
        self.assertRaises(guard.Contaminated, verify, good[:4] + good[5:])
        other = good + [message("developer", "custom policy")]
        self.assertNotEqual(verify(good)["instructions"], verify(other)["instructions"])
        for extra in [
            message("user", "# AGENTS.md instructions"),
            message("developer", "<skills_instructions>"),
            message("developer", "<tools>\n- external: service\n</tools>"),
            {"type": "event_msg", "payload": {"type": "hook_started"}},
        ]:
            self.assertRaises(guard.Contaminated, verify, good[:4] + [extra] + good[4:])

        interview_turn = json.loads(json.dumps(context))
        interview_turn["payload"]["sandbox_policy"]["type"] = "read-only"
        def final(text):
            item = message("assistant", text)
            item["payload"]["phase"] = "final_answer"
            return item

        interview_log = good + [interview_turn, message("user", interview.FIRST), final("Initial")]

        def check_interview(items):
            log.write_text("".join(json.dumps(item) + "\n" for item in items))
            return guard.check_codex(
                log, self.repo, "id", ["plan", "approve", interview.FIRST], "model", "medium", interviews=("Initial",)
            )

        self.assertEqual(check_interview(interview_log)["prompts"], 3)
        self.assertRaises(guard.Contaminated, check_interview, good + [context, *interview_log[-2:]])
        call = {"type": "response_item", "payload": {"type": "function_call"}}
        self.assertRaises(guard.Contaminated, check_interview, interview_log + [call])
        self.assertEqual(check_interview(good + [call] + interview_log[-3:])["prompts"], 3)
        self.assertRaises(guard.Contaminated, check_interview, [*good[:2], interview_turn, *interview_log[3:]])
        self.assertRaises(guard.Contaminated, check_interview, interview_log[:-1] + [final("Changed")])
        self.assertRaises(guard.Contaminated, check_interview, interview_log[:-1])
        self.assertRaises(guard.Contaminated, check_interview, interview_log + [final("Duplicate")])
        misplaced = good + [message("user", interview.FIRST), call, interview_turn, final("Initial")]
        self.assertRaises(guard.Contaminated, check_interview, misplaced)

        permissions = message("developer", "read-only policy")
        combined = message("developer", "<command_sessions>none</command_sessions>")
        combined["payload"]["content"].append({"text": "read-only policy"})
        expected = check_interview(interview_log + [permissions])["instructions"]
        self.assertEqual(check_interview(interview_log + [combined])["instructions"], expected)
        combined["payload"]["content"][0]["text"] = "<command_sessions>changed</command_sessions>"
        self.assertNotEqual(check_interview(interview_log + [combined])["instructions"], expected)
        reference = check_interview(interview_log)
        sessions = self.profile / "sessions"
        sessions.mkdir()
        log = log.rename(sessions / "rollout-id.jsonl")

        def record(name, prompt, answer):
            folder = self.base / name
            folder.mkdir()
            argv = guard.command("codex", folder, "id", "model", True, interview=True)
            (folder / "command.json").write_text(json.dumps(argv))
            (folder / "prompt").write_text(prompt)
            (folder / "answer").write_text(answer)
            events = [
                dict(type="thread.started", thread_id="id"),
                dict(type="turn.started"),
                dict(type="item.completed", item=dict(type="agent_message", phase="final_answer", text=answer)),
                dict(type="turn.completed"),
            ]
            (folder / "events.jsonl").write_text("".join(json.dumps(e) + "\n" for e in events))
            return folder

        def account(folder, reference=reference, **kwargs):
            return interview.verify(
                "codex", folder, self.repo, "id", "model", ["plan", "approve"],
                reference=reference, home=self.home, history=log, **kwargs
            )

        first = record("first", interview.FIRST, "Initial")
        seal = account(first)
        with self.assertRaisesRegex(guard.Contaminated, "interview host changed"):
            account(first, reference=dict(reference, model="other"))
        evidence = ("Keep stdout", "Wrong stream")
        prompt = interview.follow_up(*evidence)
        second = record("second", prompt, "Later")
        options = dict(earlier=(first, seal), evidence=evidence)
        self.assertRaises(guard.Contaminated, account, second, **options)
        follow = [interview_turn, message("user", prompt), final("Later")]
        with log.open("a") as file:
            file.writelines(json.dumps(e) + "\n" for e in follow)
        self.assertEqual(account(second, **options), interview.receipt(second, log))
        events = second / "events.jsonl"
        valid = events.read_text()
        for event in ("turn.started", "turn.failed", "error"):
            events.write_text(json.dumps(dict(type=event)) + "\n" + valid)
            self.assertRaises(guard.Contaminated, account, second, **options)
        events.write_text(valid.replace("item.completed", "item.started"))
        self.assertRaises(guard.Contaminated, account, second, **options)
        events.write_text(valid)
        original = log.read_text()
        for change in (
            original.replace('"source": "exec"', '"source":"exec"'),
            original.replace("Initial", "Changed"),
            original + json.dumps(message("developer", "extra policy")),
            original + json.dumps({"type": "response_item", "payload": {"type": "function_call_output"}}),
        ):
            log.write_text(change)
            self.assertRaises(guard.Contaminated, account, second, **options)
        log.write_text(original)
        (sessions / "rollout-copy.jsonl").write_text(original)
        self.assertRaises(guard.Contaminated, account, second, **options)

    def test_interview_command_must_resume_without_extra_permissions(self):
        for engine in ("codex", "claude"):
            args = (engine, self.base, "id", "model")
            self.assertRaises(guard.Contaminated, guard.command, *args, False, interview=True)
            self.assertRaises(guard.Contaminated, guard.command, *args, True, ["Bash(ls *)"], interview=True)

    def test_two_stage_interview_preserves_the_first_account(self):
        folder = self.base / "interview"
        folder.mkdir()
        command = guard.command("claude", folder, "id", "model", True, interview=True)
        self.assertEqual(command[command.index("--tools") + 1], "")
        (folder / "command.json").write_text(json.dumps(command))
        (folder / "debug.log").write_text(
            "Safe mode: a person's installed plugins are disabled\nmanaged settings enable none\n"
            "Registered 0 hooks\nproject memory is off or waits for trust\n"
        )
        init = dict(
            type="system", subtype="init", session_id="id", cwd=str(self.repo), model="model",
            tools=[], skills=[], slash_commands=[], mcp_servers=[], additional_directories=[],
            plugins=[], claude_code_version="1",
        )

        history = self.base / "claude.jsonl"
        initial = json.dumps(dict(type="user", sessionId="id", message=dict(content="task"))) + "\n"

        def write(prompt, answer, *calls):
            if prompt == interview.FIRST:
                history.write_text(initial)
            (folder / "prompt").write_text(prompt)
            (folder / "answer").write_text(answer)
            reply = dict(type="assistant", uuid=folder.name, message=dict(content=[dict(type="text", text=answer)]))
            result = dict(
                type="result", subtype="success", session_id="id", result=answer, num_turns=1, permission_denials=[]
            )
            events = [init, *calls, reply, result]
            (folder / "events.jsonl").write_text("".join(json.dumps(e) + "\n" for e in events))
            with history.open("a") as file:
                file.write(json.dumps(dict(type="user", sessionId="id", message=dict(content=prompt))) + "\n")
                file.write(json.dumps(dict(reply, sessionId="id")) + "\n")

        reference = {"version": "1", "builtins": [], "model": "model"}

        def verify(reference=reference, **kwargs):
            return interview.verify(
                "claude", folder, self.repo, "id", "model", ["task"], reference=reference, history=history, **kwargs
            )

        evidence = ("Preserve stdout", "The diagnostic appeared on stdout")
        write(interview.FIRST, "Only checked the exit code.")
        first = (folder, verify())
        self.assertRaises(guard.Contaminated, verify, evidence=evidence)
        folder = self.base / "second"
        folder.mkdir()
        command = guard.command("claude", folder, "id", "model", True, interview=True)
        (folder / "command.json").write_text(json.dumps(command))
        (folder / "debug.log").write_text((first[0] / "debug.log").read_text())
        write(interview.follow_up(*evidence), "I would compare both streams.")
        self.assertRaises(guard.Contaminated, verify)
        self.assertEqual(verify(earlier=first, evidence=evidence), interview.receipt(folder, history))
        self.assertRaises(guard.Contaminated, verify, earlier=first, evidence=("expected", "different"))
        recorded = history.read_bytes()
        size = first[1][0]
        extra = dict(type="assistant", uuid="extra", sessionId="id", message=dict(content="Unrecorded"))
        history.write_bytes(recorded[:size] + json.dumps(extra).encode() + b"\n" + recorded[size:])
        with self.assertRaisesRegex(guard.Contaminated, "Claude interview history mismatch"):
            verify(earlier=first, evidence=evidence)
        history.write_bytes(recorded)
        with self.assertRaisesRegex(guard.Contaminated, "interview host changed"):
            verify(earlier=first, evidence=evidence, reference=dict(reference, model="other"))
        stream = folder / "events.jsonl"
        valid = stream.read_text()
        answer = folder / "answer"
        original_answer = answer.read_text()
        answer.write_text((first[0] / "answer").read_text())
        stream.write_text((first[0] / "events.jsonl").read_text())
        with self.assertRaisesRegex(guard.Contaminated, "Claude interview history mismatch"):
            verify(earlier=first, evidence=evidence)
        answer.write_text(original_answer)
        for invalid in [
            valid.replace('"text": "I would', '"text": "Edited I would'),
            json.dumps(dict(type="user", message={"content": "disclosed"})) + "\n" + valid,
            json.dumps(dict(type="tool_progress")) + "\n" + valid,
            valid.replace('"permission_denials": []', '"permission_denials": [{}]'),
        ]:
            stream.write_text(invalid)
            self.assertRaises(guard.Contaminated, verify, earlier=first, evidence=evidence)
        stream.write_text(valid)
        (first[0] / "answer").write_text("Replaced")
        self.assertRaises(guard.Contaminated, verify, earlier=first, evidence=evidence)
        duplicate = (folder, interview.receipt(folder, history))
        self.assertRaises(guard.Contaminated, verify, earlier=duplicate, evidence=evidence)
        self.assertRaises(guard.Contaminated, interview.follow_up, "expected", " ")
        write(interview.FIRST, "An answer", dict(type="result", subtype="success", session_id="id", result="Other"))
        self.assertRaises(guard.Contaminated, verify)
        write(interview.FIRST, "An answer")
        self.assertEqual(verify(), interview.receipt(folder, history))
        (folder / "answer").write_text("Edited")
        self.assertRaises(guard.Contaminated, verify)
        for k, value in (("tools", ["Read"]), ("session_id", "other"), ("skills", ["helper"])):
            original = init[k]
            init[k] = value
            write(interview.FIRST, "An answer")
            self.assertRaises(guard.Contaminated, verify)
            init[k] = original
        write(interview.FIRST, "An answer", {"type": "assistant", "message": {"content": [{"type": "tool_use"}]}})
        self.assertRaises(guard.Contaminated, verify)
        write(interview.FIRST, "An answer")
        (folder / "command.json").write_text(json.dumps(guard.command("claude", folder, "id", "model", True)))
        self.assertRaises(guard.Contaminated, verify)

    def test_claude_requires_safe_startup(self):
        init = {
            "type": "system",
            "subtype": "init",
            "session_id": "id",
            "cwd": str(self.repo),
            "model": "model",
            "tools": sorted(guard.TOOLS),
            "skills": [],
            "slash_commands": [],
            "mcp_servers": [],
            "additional_directories": [],
            "plugins": [],
            "claude_code_version": "1",
        }
        events = self.base / "events.jsonl"
        debug = self.base / "debug.log"
        debug.write_text(
            "Safe mode: a person's installed plugins are disabled\nmanaged settings enable none\n"
            "Registered 0 hooks\nproject memory is off or waits for trust\n"
        )

        def verify(**kwargs):
            events.write_text(json.dumps({**init, **kwargs}) + '\n{"type":"result","subtype":"success"}\n')
            guard.check_claude(events, debug, self.repo, "id", "test", "model")

        verify()
        for field in ("skills", "slash_commands", "additional_directories", "mcp_servers"):
            self.assertRaises(guard.Contaminated, verify, **{field: ["external"]})
        self.assertRaises(guard.Contaminated, verify, plugins=[{"name": "unknown", "path": "builtin"}])
        debug.write_text(debug.read_text() + "Registered 1 hook")
        self.assertRaises(guard.Contaminated, verify)
        debug.write_text("")
        self.assertRaises(guard.Contaminated, verify)

    def test_nested_instructions(self):
        nested = self.repo / "src"
        nested.mkdir()
        (nested / "CLAUDE.md").touch()
        self.assertRaises(guard.Contaminated, guard.check_workspace, self.repo, self.env)

    def test_probe_requires_tool_results(self):
        log = self.base / "probe.jsonl"
        good = {
            "type": "command_execution",
            "exit_code": 0,
            "aggregated_output": "bd version 1.2.3 (abc)\nPython 3.13.18\nsample.txt\nordinary test fixture\n",
        }
        for item in (good, dict(good, exit_code=1), dict(good, type="agent_message")):
            log.write_text(json.dumps({"type": "item.completed", "item": item}))
            if item == good:
                guard.check_probe(log, "1.2.3", "3.13.18")
                self.assertRaises(guard.Contaminated, guard.check_probe, log, "1.2.3", "3.9.6")
            else:
                self.assertRaises(guard.Contaminated, guard.check_probe, log, "1.2.3", "3.13.18")

    def test_probe_requires_working_shell_file_commands(self):
        log = self.base / "probe.jsonl"
        versions = "bd version 1.2.3\nPython 3.13.18"

        def verify(listing, contents, reader="Bash"):
            events = []
            for index, output in enumerate((versions, listing, contents)):
                call = {"type": "tool_use", "name": reader if index == 2 else "Bash", "id": str(index)}
                result = {"type": "tool_result", "tool_use_id": str(index), "content": output}
                events.append({"type": "assistant", "message": {"content": [call]}})
                events.append({"type": "user", "message": {"content": [result]}})
            log.write_text("\n".join(map(json.dumps, events)))
            guard.check_probe(log, "1.2.3", "3.13.18")

        verify("sample.txt", "ordinary test fixture")
        self.assertRaises(guard.Contaminated, verify, "sample.txt", "ordinary test fixture", "Read")
        self.assertRaises(guard.Contaminated, verify, "", "ordinary test fixture")
        self.assertRaises(guard.Contaminated, verify, "sample.txt", "")
        self.assertRaises(guard.Contaminated, verify, "command not found: eza\nsample.txt", "ordinary test fixture")

    def test_only_linked_read_only_host_reviewer(self):
        path = self.base / "review.jsonl"
        meta = {
            "source": {"subagent": {"other": "guardian"}},
            "session_id": "id",
            "parent_thread_id": "id",
            "thread_source": "guardian_review",
            "cli_version": "1",
            "cwd": str(self.repo),
        }
        context = {"model": "codex-auto-review", "cwd": str(self.repo), "sandbox_policy": {"type": "read-only"}}

        def verify(header=meta, turn=context, extra=None):
            events = [{"type": "session_meta", "payload": header}, {"type": "turn_context", "payload": turn}]
            if extra:
                events.append({"type": "response_item", "payload": extra})
            path.write_text("".join(json.dumps(e) + "\n" for e in events))
            return guard.check_reviewer(path, self.repo, "id", "1")

        self.assertEqual(verify(), 1)
        self.assertRaises(guard.Contaminated, verify, dict(meta, parent_thread_id="other"))
        self.assertRaises(guard.Contaminated, verify, dict(meta, source="exec"))
        self.assertRaises(
            guard.Contaminated, verify, turn=dict(context, sandbox_policy={"type": "workspace-write"})
        )
        self.assertRaises(guard.Contaminated, verify, extra={"type": "function_call"})

    def test_claude_resume_requires_original_settings(self):
        session = self.base / "evidence"
        session.mkdir()
        (session / "sid").write_text("id")
        (session / "workspace").write_text(str(self.repo))
        prompts = ["plan", "approve"]
        for i, prompt in enumerate(prompts):
            turn = session / f"turn-{i}"
            turn.mkdir()
            args = guard.command("claude", turn, "id", "model", i > 0)
            (turn / "command.json").write_text(json.dumps(args))
            (turn / "prompt").write_text(prompt)
            (turn / "debug.log").write_text(
                "Safe mode: a person's installed plugins are disabled\n"
                "managed settings enable none\nRegistered 0 hooks\n"
                "project memory is off or waits for trust\n"
            )
            init = {
                "type": "system",
                "subtype": "init",
                "session_id": "id",
                "cwd": str(self.repo),
                "model": "model",
                "tools": sorted(guard.TOOLS),
                "skills": [],
                "slash_commands": [],
                "mcp_servers": [],
                "additional_directories": [],
                "plugins": [],
                "claude_code_version": "1",
            }
            (turn / "events.jsonl").write_text(json.dumps(init) + '\n{"type":"result","subtype":"success"}\n')

        def verify(**kw):
            return guard.verify_session(session, "claude", "model", prompts, **kw)

        baseline = verify()
        verify(reference=baseline)
        self.assertRaises(guard.Contaminated, verify, reference=dict(baseline, version="2"))
        unnamed = {key: value for key, value in baseline.items() if key != "model"}
        for reference in (dict(baseline, model="other"), unnamed):
            with self.subTest(reference=reference), self.assertRaisesRegex(guard.Contaminated, "clean probe: model"):
                verify(reference=reference)

        events = turn / "events.jsonl"
        recorded = events.read_text()
        result = {"type": "tool_result", "tool_use_id": "one", "content": "output"}

        def record(content):
            events.write_text(json.dumps({"type": "user", "message": {"content": content}}) + "\n" + recorded)

        for content in ("approve", [{"type": "text", "text": "approve"}], [result]):
            record(content)
            self.assertEqual(verify(), baseline)
        other = {"type": "text", "text": "other"}
        for content in ("other", "plan", [other], [result, other]):
            record(content)
            with self.subTest(content=content), self.assertRaisesRegex(guard.Contaminated, "unexpected Claude input"):
                verify()
        events.write_text(recorded)
        args.remove("--safe-mode")
        (turn / "command.json").write_text(json.dumps(args))
        self.assertRaises(guard.Contaminated, verify)
