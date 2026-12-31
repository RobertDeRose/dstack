"""Read-only Git and Beads operations shared by the installed helpers."""

import json
import os
import subprocess
import sys
from pathlib import Path


def fail(message, **details):
    print(json.dumps({"error": message, **details}), file=sys.stderr)
    sys.exit(1)


def read(*args):
    try:
        # Ask Beads for bare JSON. A wrapped result can look like a memory named "data".
        env = dict(os.environ, BD_JSON_ENVELOPE="0")
        return subprocess.run(args, capture_output=True, check=False, env=env)
    except OSError as exc:
        fail(str(exc))


def git(*args):
    result = read("git", "--no-optional-locks", *args)
    if result.returncode:
        fail(os.fsdecode(result.stderr).strip() or "Git failed")
    return os.fsdecode(result.stdout).removesuffix("\n")


def root():
    return Path(git("rev-parse", "--show-toplevel")).resolve()


def bd(*args):
    result = read("bd", "--readonly", *args, "--json")
    try:
        data = json.loads(result.stdout or result.stderr)
    except ValueError:
        fail(os.fsdecode(result.stderr).strip() or f"Invalid JSON from bd {args[0]}")
    if result.returncode or isinstance(data, dict) and "error" in data:
        if (
            args == ("where",)
            and isinstance(data, dict)
            and data.get("error") == "no_beads_directory"
        ):
            fail("missing_workspace", root=str(root()))
        fail(f"bd {args[0]} failed", detail=data)
    return data


def workspace(repo):
    for key in ("BEADS_DIR", "BEADS_DB"):
        if os.environ.get(key):
            fail(f"Verify the {key} override manually")
    info = bd("where")
    if not isinstance(info, dict) or not isinstance(info.get("path"), str):
        fail("Unknown bd where result")
    path = Path(info["path"])
    if path != repo / ".beads":
        main = git("worktree", "list", "--porcelain", "-z").split("\0", 1)[0]
        if main != f"worktree {path.parent}" or path.name != ".beads":
            fail("Unexpected Beads workspace", root=str(repo), workspace=str(path))
    return str(path)


def total_issues():
    status = bd("status")
    if not isinstance(status, dict) or not isinstance(status.get("summary"), dict):
        fail("Unexpected bd status result")
    count = status["summary"].get("total_issues")
    return count if type(count) is int and count >= 0 else None


def issue(task_id):
    if not task_id or task_id.startswith("-"):
        fail("Supply a full task ID")
    rows = bd("show", task_id)
    if not isinstance(rows, list) or len(rows) != 1 or not isinstance(rows[0], dict):
        fail("Expected one Beads issue")
    task = rows[0]
    if task.get("id") != task_id or not task.get("status"):
        fail("Expected the exact Beads ID and status", requested=task_id)
    count = task.get("comment_count")
    comments = task.get("comments") or []
    if (
        task.get("comments_omitted")
        or not isinstance(comments, list)
        or (count is None and not comments)
        or (count is not None and count != len(comments))
    ):
        comments = bd("comments", task_id)
        if not isinstance(comments, list) or len(comments) != task.get(
            "comment_count", len(comments)
        ):
            fail("Incomplete or changed comment history", task=task_id)
        task.pop("comments_omitted", None)
        task["comments"] = comments
    return task
