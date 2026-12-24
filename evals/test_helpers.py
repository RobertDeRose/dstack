"""Exercise installed-style helpers in disposable repositories."""

import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1] / "skills/dstack/scripts"


class Helpers(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        home = Path(temp.name).resolve()
        self.repo = home / "project"
        self.repo.mkdir()
        self.env = {
            "HOME": str(home),
            "PATH": os.environ["PATH"],
            "GIT_CONFIG_NOSYSTEM": "1",
        }
        self.command("git", "init", "-q")
        self.command("git", "config", "user.name", "Evaluator")
        self.command("git", "config", "user.email", "eval@example.invalid")

    def command(self, *args, stdin=None, fails=False):
        proc = subprocess.run(
            args,
            cwd=self.repo,
            check=False,
            env=self.env,
            input=stdin,
            text=True,
            capture_output=True,
            timeout=30,
        )
        self.assertEqual(proc.returncode != 0, fails, (args, proc.stdout, proc.stderr))
        return proc.stderr if fails else proc.stdout.strip()

    def helper(self, name, *args, **kwargs):
        return json.loads(self.command(sys.executable, SCRIPTS / name, *args, **kwargs))

    def changed(self, before):
        return self.helper("check-changes", "--since", "-", stdin=json.dumps(before))[
            "changed"
        ]

    def test_selected_files_and_git(self):
        name = "two words"
        source = self.repo / name
        source.write_text("initial")
        self.command("git", "add", name)
        self.command("git", "commit", "-qm", "initial")
        source.write_text("draft one")
        before = self.helper("check-changes", name, "new")
        self.assertEqual(self.changed(before), {})
        source.write_text("draft two")
        self.assertEqual(self.changed(before), {"files": [name]})
        (self.repo / "new").write_text("added")
        source.unlink()
        self.assertEqual(self.changed(before), {"git": True, "files": [name, "new"]})
        # Even an empty commit can invalidate an assumption about HEAD.
        before = self.helper("check-changes", "new")
        self.command("git", "commit", "--allow-empty", "-qm", "next")
        self.assertEqual(self.changed(before), {"git": True})

    def test_reject_unsupported_sources_and_incomplete_baselines(self):
        (self.repo / "link").symlink_to(self.repo.parent)
        for path in ("../other", "link/other", ".git/HEAD", ".beads/config.yaml", "."):
            with self.subTest(path=path):
                self.helper("check-changes", path, fails=True)
        self.helper("check-changes", "--since", "{}", fails=True)

    def test_unusable_workspace_is_not_missing(self):
        fake = self.repo / "bd"
        fake.write_text("""#!/bin/sh
case "$1 $2" in
    '--version ') echo "bd version $VERSION" ;;
    '--readonly where') printf '{"path":"%s/.beads"}' "$PWD" ;;
    '--readonly status') echo 'migration needed' >&2; exit 1 ;;
    '--readonly show') echo '[{"id":"p-1","status":"open","comment_count":0}]' ;;
    '--readonly ready') echo "$READY" ;;
    *) exit 2 ;;
esac
""")
        fake.chmod(0o755)
        self.env.update(PATH=f"{self.repo}:{self.env['PATH']}", VERSION="1.2.1")
        self.assertIn("1.2.2", self.helper("preflight", fails=True)["error"])
        self.env["VERSION"] = "1.10.0"
        self.assertIn("migration", self.helper("preflight", fails=True)["error"])
        self.env["READY"] = '{"truncated":true}'
        self.helper("task-context", "p-1", fails=True)
        self.env["READY"] = "[]"
        self.helper("task-context", "p-2", fails=True)

    @unittest.skipUnless(shutil.which("bd"), "requires Beads")
    def test_real_tracking_and_decisions(self):
        self.assertEqual(
            self.helper("preflight", fails=True)["error"], "missing_workspace"
        )
        self.command(
            "bd",
            "init",
            "--stealth",
            "--non-interactive",
            "--init-if-missing",
            "--skip-agents",
            "--skip-hooks",
        )
        self.assertEqual(self.helper("preflight")["root"], str(self.repo))
        one, two = [
            self.command("bd", "create", title, "--silent")
            for title in ("Review", "Build")
        ]
        self.command("bd", "comments", "add", two, "Preserve stdout")
        context = self.helper("task-context", two)
        self.assertTrue(context["in_ready"])
        self.assertEqual(context["issue"]["comments"][0]["text"], "Preserve stdout")
        self.assertNotIn(one, json.dumps(context))
        self.command("bd", "dep", "add", two, one)
        blocked = self.helper("task-context", two)
        self.assertFalse(blocked["in_ready"])
        self.assertEqual(blocked["issue"]["status"], "open")
        before = self.helper("check-changes", "--issue", two, "--memory", "timeout")
        self.assertEqual(self.changed(before), {})
        self.command("bd", "comments", "add", two, "Preserve stderr")
        self.command("bd", "remember", "Set timeout to 45")
        self.assertEqual(
            self.changed(before), {"issues": [two], "memories": ["timeout"]}
        )
        self.assertEqual(self.command("git", "status", "--porcelain"), "")
        self.env["BEADS_DIR"] = str(self.repo.parent / "override")
        self.assertNotEqual(
            self.helper("preflight", fails=True)["error"], "missing_workspace"
        )


if __name__ == "__main__":
    unittest.main()
