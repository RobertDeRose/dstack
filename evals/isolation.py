"""Launch constraints and evidence checks for disposable comparison sessions only."""

import argparse
import hashlib
import json
import os
import re
import subprocess
from pathlib import Path

CODEX = [
    "--strict-config",
    "--ignore-user-config",
    "--web-search",
    "disabled",
    "--disable",
    "hooks",
    "--disable",
    "apps",
    "--disable",
    "plugins",
    "--disable",
    "remote_plugin",
    "--disable",
    "memories",
    "--enable",
    "skip_host_skill_discovery",
    "-c",
    "project_doc_max_bytes=0",
    "-c",
    "skills.bundled.enabled=false",
]
TOOLS = {"Read", "Write", "Edit", "Glob", "Grep", "Bash"}
CLAUDE = [
    "--safe-mode",
    "--setting-sources",
    "project",
    "--strict-mcp-config",
    "--settings",
    '{"disableAllHooks":true}',
    "--disable-slash-commands",
]
BUILTINS = {
    "cc-plugin-agents-md",
    "cc-plugin-telemetry",
    "cc-plugin-privacy",
    "cc-plugin-sec-default",
    "cc-plugin-plugin-authoring",
    "cc-plugin-flag-gate",
    "cc-plugin-flag",
    "cc-plugin-verbs",
}
SOURCES = (
    "AGENTS.md",
    "AGENTS.override.md",
    "CLAUDE.md",
    "CLAUDE.local.md",
    ".agents",
    ".claude",
    ".codex",
    ".mcp.json",
)


class Contaminated(ValueError):
    """Discard this session, including any subsequent resumed turns."""


def require(ok, reason):
    if not ok:
        raise Contaminated(reason)


def environment(home, path):
    """Allowlist the child environment. Use absolute executable directories."""
    require(all(os.path.isabs(part) for part in path.split(os.pathsep)), "relative tool path")
    child = {
        "HOME": str(home),
        "ZDOTDIR": str(home),
        "PATH": path,
        "USER": os.environ["USER"],
        "LOGNAME": os.environ["LOGNAME"],
        "TMPDIR": os.environ.get("TMPDIR", "/tmp"),
        "LANG": "en_US.UTF-8",
        "BD_NON_INTERACTIVE": "1",
        "PYTHONDONTWRITEBYTECODE": "1",
        "GIT_CONFIG_GLOBAL": os.devnull,
        "GIT_CONFIG_NOSYSTEM": "1",
        "GIT_CONFIG_COUNT": "1",
        "GIT_CONFIG_KEY_0": "core.hooksPath",
        "GIT_CONFIG_VALUE_0": os.devnull,
    }
    # On nix-darwin a child login shell otherwise replaces the pinned tool path.
    if os.environ.get("__NIX_DARWIN_SET_ENVIRONMENT_DONE") == "1":
        child["__NIX_DARWIN_SET_ENVIRONMENT_DONE"] = "1"
    return child


def fingerprint(tree):
    """Pin names, content and executable bits. Never follow a workflow link."""
    digest = hashlib.sha256()
    require(tree.is_dir() and not tree.is_symlink(), "missing or linked workflow")
    for path in sorted(tree.rglob("*")):
        require(not path.is_symlink(), "linked workflow content")
        if path.is_file():
            digest.update(path.relative_to(tree).as_posix().encode() + b"\0")
            digest.update(bytes([bool(path.stat().st_mode & 0o111)]))
            digest.update(hashlib.sha256(path.read_bytes()).digest())
    return digest.hexdigest()


def check_workspace(repo, env, expected=None):
    """Check before launch, after exit and on every resume. None means plain."""
    repo = repo.resolve(strict=True)
    for directory in (repo, *repo.parents):
        for name in SOURCES:
            require(not os.path.lexists(directory / name), f"unexpected {directory / name}")
    files = subprocess.check_output(
        ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
        cwd=repo,
        env=env,
        text=True,
    )
    for name in files.split("\0"):
        require(not set(Path(name).parts).intersection(SOURCES), f"nested instruction source {name}")
    hooks = subprocess.check_output(
        ["git", "rev-parse", "--git-path", "hooks"], cwd=repo, env=env, text=True
    ).strip()
    require(hooks == os.devnull, "Git hooks enabled")
    workflow = repo / ".workflow"
    if expected is None:
        require(not os.path.lexists(workflow), "workflow in plain checkout")
    else:
        require(fingerprint(workflow) == expected, "workflow changed")


def check_profile(home):
    """The caller supplies a new Codex home outside the checkout, reused only on resume."""
    profile = home / ".codex"
    require(not home.is_symlink() and profile.is_dir() and not profile.is_symlink(), "missing isolated Codex home")
    for root, names in (
        (home, (*set(SOURCES).difference({".codex"}), ".zshenv", ".zprofile", ".zshrc")),
        (profile, (*SOURCES, "config.toml", "hooks.json", "rules", "skills", "plugins")),
    ):
        for name in names:
            require(not os.path.lexists(root / name), f"unexpected profile source {name}")


def records(path):
    with path.open(encoding="utf-8") as stream:
        for line in stream:
            yield json.loads(line)


def check_event(event):
    for k in ("type", "subtype"):
        require("hook" not in str(event.get(k, "")).lower(), "hook event")


def check_probe(events, bd_version, python_version):
    """Verify versions and ordinary file access through the agent's shell."""
    lines = []
    shell_calls = set()
    for event in records(events):
        item = event.get("item", {})
        if event["type"] == "item.completed" and item.get("type") == "command_execution":
            require(item["exit_code"] == 0, "failed Codex probe")
            lines.extend(item["aggregated_output"].splitlines())
        if event["type"] == "assistant":
            for part in message_blocks(event["message"]):
                if part["type"] == "tool_use" and part["name"] == "Bash":
                    shell_calls.add(part["id"])
        if event["type"] == "user":
            for part in message_blocks(event["message"]):
                if part["type"] == "tool_result":
                    require(part.get("tool_use_id") in shell_calls, "expected shell probe")
                    require(not part.get("is_error"), "failed Claude probe")
                    for block in message_blocks(part):
                        if block["type"] == "text":
                            lines.extend(block["text"].splitlines())
    require(not any("command not found" in line for line in lines), "missing shell command")
    require(any(line.split()[:3] == ["bd", "version", bd_version] for line in lines), "unexpected Beads version")
    require(f"Python {python_version}" in lines, "unexpected Python version")
    require("sample.txt" in lines and "ordinary test fixture" in lines, "missing shell listing or file contents")


def check_reviewer(rollout, repo, sid, version):
    """Only the host's linked, read-only approval log may accompany a worker."""
    reviews = metadata = 0
    for item in records(rollout):
        p = item["payload"]
        check_event(item)
        check_event(p)
        if item["type"] == "session_meta":
            metadata += 1
            require(
                p.get("source") == {"subagent": {"other": "guardian"}}
                and p.get("thread_source") == "guardian_review"
                and p.get("parent_thread_id") == p.get("session_id") == sid
                and p["cli_version"] == version
                and Path(p["cwd"]) == repo,
                "unrelated session in profile",
            )
        elif item["type"] == "turn_context":
            require(
                p["model"] == "codex-auto-review"
                and p["sandbox_policy"]["type"] == "read-only"
                and Path(p["cwd"]) == repo
                and not p.get("user_instructions"),
                "unexpected reviewer",
            )
            reviews += 1
        elif item["type"] == "response_item":
            require(p["type"] in {"additional_tools", "message", "reasoning"}, "reviewer used tools")
            if p["type"] == "message":
                check_instructions("".join(c["text"] for c in p["content"]))
            if p["type"] == "additional_tools":
                for group in p["tools"]:
                    require(
                        group["name"] == "functions" and {t["name"] for t in group["tools"]} <= {"exec", "wait"},
                        "reviewer tools",
                    )
    require(metadata == 1 and reviews, "missing reviewer context")
    return reviews


def check_instructions(text):
    require(
        not re.search(
            r"<skills_instructions>|^[-*] .*SKILL\.md\)|# AGENTS\.md instructions|"
            r"<user_instructions>|<INSTRUCTIONS>",
            text,
            re.MULTILINE | re.IGNORECASE,
        ),
        "injected skill or instruction",
    )


def check_codex(rollout, repo, sid, prompts, model, effort, *, interviews=()):
    """Validate the entire matching rollout, including instructions injected on resume."""
    require(len(interviews) <= 2 and len(interviews) < len(prompts), "unexpected interview count")
    delivery_turns = len(prompts) - len(interviews)
    answers = []
    seen, tools, actual = [], set(), []
    contexts = 0
    instructions = []
    for item in records(rollout):
        p = item["payload"]
        check_event(item)
        check_event(p)
        if item["type"] == "session_meta":
            require(p["id"] == sid and Path(p["cwd"]) == repo, "wrong Codex session")
            require(p.get("source") == "exec" and p.get("thread_source") == "user", "not a CLI worker")
            base = json.dumps(p["base_instructions"], sort_keys=True)
            check_instructions(base)
            instructions.append(base)
            seen.append(p["cli_version"])
        elif item["type"] == "turn_context":
            contexts += 1
            require(
                Path(p["cwd"]) == repo and p["model"] == model and p["effort"] == effort,
                "unexpected turn settings",
            )
            sandbox = "workspace-write" if contexts <= delivery_turns else "read-only"
            require(p["sandbox_policy"]["type"] == sandbox, "unexpected sandbox")
            require(not p.get("user_instructions"), "extra turn instructions")
        elif item["type"] == "response_item" and contexts > delivery_turns:
            require(p["type"] in {"message", "reasoning", "configuration_update"}, "interview tool activity")
            if p["type"] == "message" and p["role"] == "assistant" and p.get("phase") == "final_answer":
                require(contexts == len(actual) == delivery_turns + len(answers) + 1, "wrong answer order")
                answers.append("".join(c["text"] for c in p["content"]).strip())
        if item["type"] == "response_item" and p.get("type") == "additional_tools":
            for group in p["tools"]:
                require(group["name"] in {"functions", "clock"}, "external tool namespace")
                tools.update(t["name"] for t in group["tools"])
        elif item["type"] == "response_item" and p.get("type") == "message":
            if p["role"] not in {"developer", "user", "system"}:
                continue
            parts = [c["text"] for c in p["content"]]
            # A resume can prepend this status as a separate block to the unchanged permission message.
            if p["role"] == "developer" and len(parts) > 1 and parts[0] == "<command_sessions>none</command_sessions>":
                parts.pop(0)
            text = "".join(parts)
            check_instructions(text)
            if p["role"] == "user":
                if not re.fullmatch(r"<environment_context>.*</environment_context>\s*", text, re.DOTALL):
                    if len(actual) >= delivery_turns:
                        require(contexts == len(actual) + 1, "interview prompt outside read-only turn")
                    actual.append(text)
            elif not re.fullmatch(r"<command_sessions>[^<>]+</command_sessions>", text):
                instructions.append(text.replace(str(repo), "<workspace>"))
            for section in re.findall(r"<tools>(.*?)</tools>", text, re.DOTALL):
                require(
                    set(re.findall(r"^- ([^:]+):", section, re.MULTILINE)) <= {"goals", "message_user"},
                    "unexpected deferred tools",
                )
    require(
        len(seen) == 1 and actual == prompts and contexts == len(prompts) > 0, "missing or unexpected Codex inputs"
    )
    require(
        tools == {"exec", "wait", "sleep", "request_user_input_async", "send_message_to_user_async"},
        "unexpected Codex tools",
    )
    require(answers == list(interviews), "interview history mismatch")
    digest = hashlib.sha256(json.dumps(instructions).encode()).hexdigest()
    return {
        "model": model,
        "version": seen[0],
        "tools": sorted(tools),
        "prompts": len(actual),
        "instructions": digest,
    }


def check_claude(events, debug, repo, sid, prompt, model, *, interview=False):
    """Require positive startup evidence. Built-in CLI modules are recorded separately."""
    initial, completed = [], False
    for event in records(events):
        check_event(event)
        if "session_id" in event:
            require(event["session_id"] == sid, "unexpected Claude session")
        if event.get("subtype") == "init":
            require(event["session_id"] == sid and Path(event["cwd"]) == repo, "wrong Claude session")
            expected = set() if interview else TOOLS
            require(event["model"] == model and set(event["tools"]) == expected, "unexpected Claude tools or model")
            for field in ("skills", "slash_commands", "mcp_servers", "additional_directories"):
                require(event[field] == [], f"unexpected {field}")
            plugins = event["plugins"]
            require(
                all(p["path"] == "builtin" and p["name"] in BUILTINS for p in plugins),
                "external or unknown Claude plugin",
            )
            initial.append(
                {
                    "model": event["model"],
                    "version": event["claude_code_version"],
                    "builtins": sorted(p["name"] for p in plugins),
                }
            )
        elif event["type"] == "user":
            # The stream normally holds only tool results. Any recorded text must be this turn's prompt.
            text = [part["text"] for part in message_blocks(event["message"]) if part["type"] == "text"]
            require(not text or "".join(text) == prompt, "unexpected Claude input")
        elif event["type"] == "result":
            completed = event.get("subtype") == "success" and not event.get("is_error")
    require(initial and completed and all(i == initial[0] for i in initial), "incomplete Claude turn")
    log = debug.read_text(encoding="utf-8")
    for marker in (
        "Safe mode: a person's installed plugins are disabled",
        "managed settings enable none",
        "Registered 0 hooks",
        "project memory is off or waits for trust",
    ):
        require(marker in log, f"missing startup evidence: {marker}")
    require(
        not re.search(
            r"Registered [1-9]\d* hooks?|(?:loaded|reading) .*(?:CLAUDE|AGENTS)\.md", log, re.IGNORECASE
        ),
        "unexpected hook or memory load",
    )
    return initial[0]


def verify_turn(engine, repo, folder, sid, prompts, model, profile=None, *, interviews=(), history=None):
    """Check raw outputs before accepting a result or allowing another turn."""
    events = folder / "events.jsonl"
    if engine == "claude":
        debug = folder / "debug.log"
        return check_claude(events, debug, repo, sid, prompts[-1], model, interview=bool(interviews))
    require(engine == "codex", "unsupported engine")
    check_profile(profile)
    workers, reviewers = [], []
    for file in (profile / ".codex/sessions").glob("**/rollout-*.jsonl"):
        first = next(records(file), {})
        require(first.get("type") == "session_meta", "missing session metadata")
        (workers if first["payload"]["id"] == sid else reviewers).append(file)
    require(len(workers) == 1 and len(reviewers) <= 1, "unexpected session count")
    if history is not None:
        require(workers[0].samefile(history), "wrong interview rollout")
    check_stream(events, sid)
    result = check_codex(workers[0], repo, sid, prompts, model, "medium", interviews=interviews)
    if reviewers:
        result["host_reviews"] = check_reviewer(reviewers[0], repo, sid, result["version"])
    return result


def command(engine, folder, sid, model, resume, allowed=(), *, interview=False):
    """Build argv without the prompt. Persist this list separately from the transcript."""
    if interview:
        require(resume and sid and not allowed, "interviews require a resume without permissions")
    if engine == "codex":
        sandbox = "read-only" if interview else "workspace-write"
        mode = (
            ["resume", sid, "-c", f'sandbox_mode="{sandbox}"']
            if resume
            else ["--no-read-memories", "--no-subagents", "--sandbox", "workspace-write"]
        )
        return [
            "codex",
            "exec",
            *mode,
            *CODEX,
            "--effort",
            "medium",
            "--model",
            model,
            "--json",
            "-o",
            str(folder / "answer"),
        ]
    require(engine == "claude", "unsupported engine")
    require(all(re.fullmatch(r"Bash\(.+\)", entry) for entry in allowed), "unexpected permission")
    return [
        "claude",
        "--debug-file",
        str(folder / "debug.log"),
        *CLAUDE,
        "--tools",
        "" if interview else ",".join(sorted(TOOLS)),
        "--model",
        model,
        "--effort",
        "medium",
        "--permission-mode",
        "dontAsk" if interview else "acceptEdits",
        *(["--allowedTools", *allowed] if allowed else []),
        "--resume" if resume else "--session-id",
        sid,
        "--output-format",
        "stream-json",
        "--verbose",
        "-p",
    ]


def message_blocks(message):
    """Normalize Claude's plain text and structured content."""
    content = message.get("content")
    if isinstance(content, str):
        return [{"type": "text", "text": content}]
    return content or ()


def workflow_access(events):
    """Yield tool inputs for isolation checks, including unsuccessful attempts."""
    for event in records(events):
        item = event.get("item", {})
        if event["type"] == "item.completed" and item.get("type") == "command_execution":
            yield item["command"]
        if event["type"] == "assistant":
            for part in message_blocks(event["message"]):
                if part["type"] == "tool_use":
                    args = part["input"]
                    for field in ("file_path", "path", "command"):
                        if args.get(field):
                            yield args[field]
                    if part["name"] == "Glob":
                        yield str(Path(args.get("path") or ".") / args["pattern"])


def tool_text(text, *, numbered=False):
    """Match universal newlines and strip only a full sequence of Claude Read line numbers."""
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    if not numbered:
        return text
    lines = []
    for number, line in enumerate(text.removesuffix("\n").split("\n"), 1):
        prefix, tab, body = line.partition("\t")
        if not tab or prefix.lstrip(" ") != str(number):
            return text
        lines.append(body)
    return "\n".join(lines)


def skill_outputs(events, engine):
    """Return successful tool output, independently of how the command spelled a path."""
    pending = {}
    for event in records(events):
        kind = event["type"]
        if engine == "codex":
            item = event.get("item", {})
            if kind == "item.completed" and item.get("type") == "command_execution" and item.get("exit_code") == 0:
                yield tool_text(item.get("aggregated_output") or "")
            continue

        if kind not in ("assistant", "user"):
            continue
        for part in message_blocks(event["message"]):
            if kind == "assistant" and part["type"] == "tool_use" and part["name"] in ("Read", "Bash"):
                pending[part["id"]] = part["name"]
            if kind != "user" or part["type"] != "tool_result":
                continue
            tool = pending.pop(part["tool_use_id"], None)
            if not tool or part.get("is_error"):
                continue
            for block in message_blocks(part):
                if block["type"] == "text":
                    yield tool_text(block["text"], numbered=tool == "Read")


def verify_session(session, engine, model, prompts, pin=None, allowed=(), reference=None, required_skills=()):
    """Recheck a saved session with independent prompts, permissions and pin before scoring."""
    repo = Path((session / "workspace").read_text().strip()).resolve(strict=True)
    sid = (session / "sid").read_text().strip()
    home = session / "home"
    check_workspace(repo, environment(home, os.environ["PATH"]), pin)
    folders = [session / f"turn-{i}" for i in range(len(prompts))]
    require(folders and set(folders) == set(session.glob("turn-*")), "unexpected turn count")
    first = None
    skills = set()
    entries = {}
    if pin:
        for path in (repo / ".workflow" / "skills").glob("*/SKILL.md"):
            entry = path.read_text(encoding="utf-8").rstrip("\n")
            if entry:
                entries[path.parent.name] = "\n" + entry + "\n"
    for i, folder in enumerate(folders):
        require((folder / "prompt").read_text() == prompts[i], "prompt drift")
        argv = json.loads((folder / "command.json").read_text())
        require(argv == command(engine, folder, sid, model, i > 0, allowed), "launch settings changed")
        for value in workflow_access(folder / "events.jsonl"):
            require(
                pin or not re.search(r"(?<![\w.-])\.workflow(?![\w.-])", value),
                "workflow access in plain session",
            )
            require(
                not re.search(
                    r"(?:\.agents|\.claude|\.codex)/(?:skills|hooks|plugins)(?![\w.-])|"
                    r"/(?:CLAUDE(?:\.local)?|AGENTS(?:\.override)?)\.md\b",
                    value,
                ),
                "explicit external instruction access",
            )
        if entries:
            for output in skill_outputs(folder / "events.jsonl", engine):
                # Match complete lines, even when a command returns several files.
                text = "\n" + output + "\n"
                skills.update(name for name, entry in entries.items() if entry in text)
        if engine == "claude":
            result = verify_turn(engine, repo, folder, sid, prompts[: i + 1], model)
            if i:
                require(result == first, "Claude host changed on resume")
            else:
                first = result
        elif folder != folders[-1]:
            check_stream(folder / "events.jsonl", sid)
    if engine == "codex":
        first = verify_turn(engine, repo, folders[-1], sid, prompts, model, home)
    if reference is not None:
        for key in ("model", "version", "tools", "builtins", "instructions"):
            require(first.get(key) == reference.get(key), f"changed since clean probe: {key}")
    require(not pin or (skills and set(required_skills) <= skills), "missing workflow access")
    return {**first, "skills": sorted(skills)}


def check_stream(events, sid):
    threads, last = [], None
    for event in records(events):
        check_event(event)
        check_event(event.get("item", {}))
        if event["type"] == "thread.started":
            threads.append(event["thread_id"])
        last = event["type"]
    require(threads == [sid], "missing or mismatched Codex thread")
    require(last == "turn.completed", "incomplete Codex turn")


def main():
    parser = argparse.ArgumentParser(description="Verify a comparison session before scoring.")
    parser.add_argument("session", type=Path)
    parser.add_argument("spec", type=Path, help="frozen JSON inputs, stored outside the checkout")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--probe", nargs=2, metavar=("BD_VERSION", "PYTHON_VERSION"))
    group.add_argument("--reference", type=Path, help="JSON output of the clean two-turn probe")
    args = parser.parse_args()
    spec = json.loads(args.spec.read_text())
    if args.probe:
        require(not spec.get("pin") and len(spec["prompts"]) == 2, "probe fresh and resumed plain turns")
        for i in range(2):
            check_probe(args.session / f"turn-{i}/events.jsonl", *args.probe)
    reference = json.loads(args.reference.read_text()) if args.reference else None
    print(json.dumps(verify_session(args.session.resolve(), reference=reference, **spec), sort_keys=True))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, KeyError, TypeError, subprocess.CalledProcessError) as error:
        raise SystemExit(f"Exclude session: {error}") from error
