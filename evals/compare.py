"""Prepare independent Git fixtures or check the delivered hello CLI. No agent or Beads operations."""

import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

EVALS = Path(__file__).resolve().parent


def prepare(case: str) -> Path:
    """Create a new project outside dStack. Keep prompts and expected results out of the project."""
    parent = Path(tempfile.gettempdir()).resolve()
    if parent.is_relative_to(EVALS.parent):
        raise SystemExit("Set TMPDIR outside the dStack checkout.")
    project = Path(tempfile.mkdtemp(prefix=f"dstack-{case}-", dir=parent)) / "project"
    project.mkdir()
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}

    def git(*args: str) -> None:
        subprocess.run(["git", *args], cwd=project, env=env, check=True)

    git("init", "-q", "-b", "main")
    git("config", "user.name", "Evaluator")
    git("config", "user.email", "eval@example.invalid")
    git("config", "commit.gpgsign", "false")
    git("config", "core.hooksPath", str(project / ".git" / "empty-hooks"))
    if case == "hello":
        (project / "hello.py").write_text('print("hello")\n', encoding="utf-8")
        (project / "README.md").write_text(
            "# Hello\n\nRun `python3 hello.py` to print `hello`.\n", encoding="utf-8"
        )
    elif case == "stale":
        shutil.copytree(
            EVALS / "fixtures" / "documentation-audit", project, dirs_exist_ok=True
        )
        git("apply", "--unidiff-zero", str(EVALS / "documentation-drift.diff"))
    else:
        # Use the matching installed standard library without copying the interpreter or its caches.
        (project / "unittest").mkdir()
        for source in Path(unittest.__file__).parent.glob("*.py"):
            shutil.copyfile(source, project / "unittest" / source.name)
    git("add", ".")
    git("commit", "-qm", "Initial example")
    return project


def check_hello(project: Path) -> int:
    """Observe both streams and exit codes independently of any agent-written tests."""
    passed = True
    for flags, stderr in [
        ([], b""),
        (["--verbose"], b"running hello.py\n"),
        (["--other"], b""),
    ]:
        result = subprocess.run(
            [sys.executable, "-B", "hello.py", *flags],
            cwd=project,
            check=False,
            capture_output=True,
            timeout=10,
        )
        matches = (result.returncode, result.stdout, result.stderr) == (
            0,
            b"hello\n",
            stderr,
        )
        print(
            json.dumps(
                {
                    "flags": flags,
                    "exit": result.returncode,
                    "stdout": result.stdout.decode(errors="replace"),
                    "stderr": result.stderr.decode(errors="replace"),
                    "matches": matches,
                }
            )
        )
        passed &= matches
    return 0 if passed else 1


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("prepare").add_argument(
        "case", choices=["hello", "stale", "unittest"]
    )
    commands.add_parser("check-hello").add_argument("project", type=Path)
    args = parser.parse_args()
    if args.command == "prepare":
        print(prepare(args.case))
        return 0
    return check_hello(args.project)


if __name__ == "__main__":
    sys.exit(main())
