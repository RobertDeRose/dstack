"""Exercise the evaluation guard with disposable repositories and CLI evidence."""

import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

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
            guard.check_claude(events, debug, self.repo, "id", "model")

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
            "aggregated_output": "bd version 1.2.3 (abc)\nPython 3.13.18\n",
        }
        for item in (good, dict(good, exit_code=1), dict(good, type="agent_message")):
            log.write_text(json.dumps({"type": "item.completed", "item": item}))
            if item == good:
                guard.check_probe(log, "1.2.3", "3.13.18")
                self.assertRaises(guard.Contaminated, guard.check_probe, log, "1.2.3", "3.9.6")
            else:
                self.assertRaises(guard.Contaminated, guard.check_probe, log, "1.2.3", "3.13.18")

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
        args.remove("--safe-mode")
        (turn / "command.json").write_text(json.dumps(args))
        self.assertRaises(guard.Contaminated, verify)
