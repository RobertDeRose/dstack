"""Exercise installed-style helpers in disposable repositories."""

import json
import os
import signal
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1] / "skills/dstack/scripts"


class CheckOutput(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="check output ")
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()

    def invoke(self, *args, status=0, encoding="utf-8"):
        result = subprocess.run(
            [sys.executable, SCRIPTS / "check-output", *args],
            cwd=self.root,
            env=dict(os.environ, TMPDIR=str(self.root), TEMP=str(self.root), TMP=str(self.root),
                     PYTHONIOENCODING=encoding),
            text=True,
            capture_output=True,
            timeout=15,
        )
        self.assertEqual(result.returncode, status, result)
        label, *summary = result.stdout.splitlines()
        self.assertTrue(label.startswith("log: "))
        log = Path(label.removeprefix("log: "))
        self.assertEqual(log.parent.resolve(), self.root)
        if os.name == "posix":
            self.assertEqual(log.stat().st_mode & 0o077, 0)
        return log, "\n".join(summary)

    def test_preserves_bytes_arguments_and_successful_status(self):
        body = (
            "import os,sys\n"
            "os.write(1, sys.argv[1].encode() + b'\\n' + b'progress\\n'*5000)\n"
            "os.write(2, b'0 errors\\nall passed\\n')"
        )
        literal = "two words & * $HOME"
        log, text = self.invoke(sys.executable, "-c", body, literal)
        self.assertEqual(log.read_bytes(), literal.encode() + b"\n" + b"progress\n"*5000 + b"0 errors\nall passed\n")
        self.assertIn("exit: 0", text)
        self.assertIn("all passed", text)
        self.assertLess(len(text), 200)

    def test_quiet_success_keeps_log_and_failure_keeps_diagnostics(self):
        log, text = self.invoke("--quiet", sys.executable, "-c", "print('passed')")
        self.assertEqual(text, "exit: 0")
        self.assertEqual(log.read_bytes(), b"passed\n")
        failed, text = self.invoke(
            "--quiet", sys.executable, "-c", "print('error: failed'); raise SystemExit(4)", status=4
        )
        self.assertIn("exit: 4", text)
        self.assertIn("error: failed", text)
        self.assertNotEqual(log, failed)

    @unittest.skipUnless(os.name == "posix", "can unlink an open log")
    def test_quiet_missing_log_invalidates_success(self):
        result = subprocess.run(
            [sys.executable, SCRIPTS / "check-output", "--quiet", sys.executable, "-c",
             "import pathlib; next(pathlib.Path.cwd().glob('dstack-*.log')).unlink()"],
            cwd=self.root, env=dict(os.environ, TMPDIR=str(self.root)), text=True, capture_output=True, timeout=15,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("exit: 0", result.stdout)
        self.assertIn("verification log unavailable", result.stderr)

    def test_failure_before_progress_and_very_long_lines(self):
        body = (
            "import os\n"
            "os.write(2, b'error: lost option\\n')\n"
            "os.write(1, b'FAILED case\\n'*500 + b'x'*2000000 + b'\\nend\\xff')\n"
            "raise SystemExit(23)"
        )
        log, text = self.invoke(sys.executable, "-c", body, status=23)
        self.assertEqual(log.read_bytes(), b"error: lost option\n" + b"FAILED case\n"*500 + b"x"*2000000 + b"\nend\xff")
        self.assertIn("exit: 23", text)
        self.assertIn("1  error: lost option", text)
        self.assertIn("503  end", text)
        self.assertLess(len(text), 2500)

    def test_option_separator_and_diagnostics_on_ascii_console(self):
        script = self.root / "-check.py"
        script.write_text(
            "import os\n"
            "os.write(2, b'0 failed\\n'*6 + 'error: café\\n'.encode() + b'progress\\n'*20)\n"
            "raise SystemExit(5)\n",
            encoding="utf-8",
        )
        log, text = self.invoke(sys.executable, "--", script.name, status=5, encoding="ascii")
        self.assertIn("7  error: caf", text)
        self.assertIn("café".encode(), log.read_bytes())

    def test_silent_check_and_missing_command_have_separate_logs(self):
        one, text = self.invoke(sys.executable, "-c", "pass")
        two, _ = self.invoke(str(self.root / "missing"), status=127)
        self.assertNotEqual(one, two)
        self.assertEqual(one.read_bytes(), b"")
        self.assertIn("exit: 0", text)

    @unittest.skipUnless(os.name == "posix", "POSIX signal semantics")
    def test_signalled_child(self):
        log, text = self.invoke(
            sys.executable, "-c", "import os,signal; os.kill(os.getpid(), signal.SIGTERM)",
            status=128 + signal.SIGTERM,
        )
        self.assertIn(f"signal: {int(signal.SIGTERM)}", text)
        self.assertTrue(log.exists())


class Helpers(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        home = Path(temp.name).resolve()
        self.temp = home / "temporary files #1"
        self.temp.mkdir()
        self.repo = home / "project"
        self.repo.mkdir()
        self.env = {
            "HOME": str(home),
            "TMPDIR": str(self.temp),
            "PATH": os.environ["PATH"],
            "GIT_CONFIG_NOSYSTEM": "1",
        }
        self.command("git", "init", "-q")
        self.command("git", "config", "user.name", "Evaluator")
        self.command("git", "config", "user.email", "eval@example.invalid")

    def command(self, *args, stdin=None, fails=False, status=None):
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
        if status is not None:
            self.assertEqual(proc.returncode, status, (args, proc.stdout, proc.stderr))
        else:
            self.assertEqual(proc.returncode != 0, fails, (args, proc.stdout, proc.stderr))
        return proc.stderr if proc.returncode else proc.stdout.strip()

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

    def test_saved_evidence_across_processes(self):
        source = self.repo / "first draft"
        source.write_text("one")
        saved = self.helper("check-changes", "--save", source.name)
        ref = saved["since"]
        self.assertNotIn(source.name, ref)
        path = Path(ref[1:].rpartition("#")[0])
        self.assertEqual(path.parent, self.temp)
        if os.name == "posix":
            self.assertEqual(path.stat().st_mode & 0o077, 0)
        self.assertEqual(self.helper("check-changes", "--since", ref), {"changed": {}})
        source.write_text("two")
        changed = self.helper("check-changes", "--since", ref)
        self.assertEqual(changed, {"changed": {"files": [source.name]}})
        other = self.helper("check-changes", "--save", source.name)["since"]
        self.assertNotEqual(ref, other)
        path.write_text(json.dumps(self.helper("check-changes", source.name)))
        self.helper("check-changes", "--since", ref, fails=True)
        path.unlink()
        self.helper("check-changes", "--since", ref, fails=True)
        self.command(sys.executable, SCRIPTS / "check-changes", "--since", other, "--save", fails=True)
        self.assertEqual(self.helper("check-changes", "--s", other), {"changed": {}})
        self.env["TMPDIR"] = str(self.repo)
        self.helper("check-changes", "--save", source.name, fails=True)
        self.assertEqual(list(self.repo.glob("dstack-*.json")), [])

    def test_saved_evidence_names_files_it_could_not_read(self):
        source = self.repo / "src/config.py"
        source.parent.mkdir()
        source.write_text("timeout = 30")
        self.assertNotIn("missing", self.helper("check-changes", "--save", "src/config.py"))
        # A mistyped path matches itself forever, so the capture has to expose it.
        saved = self.helper("check-changes", "--save", "src/config.py", "config.py", "src/new.py")
        self.assertEqual(saved["missing"], ["config.py", "src/new.py"])
        # A planned file is legitimately absent and must still be noticed when it appears.
        (self.repo / "src/new.py").write_text("added")
        self.assertEqual(
            self.helper("check-changes", "--since", saved["since"]), {"changed": {"files": ["src/new.py"]}}
        )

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

    def test_compact_fetches_omitted_comments_or_rejects_incomplete_history(self):
        fake = self.repo / "bd"
        fake.write_text("""#!/bin/sh
case "$2" in
    where) printf '{"path":"%s/.beads"}' "$PWD" ;;
    show) echo '[{"id":"p-1","status":"open","comments_omitted":true,
                  "comment_count":2,"comments":[{"text":"First"}]}]' ;;
    comments) echo "$HISTORY" ;;
    ready) echo '[{"id":"p-1"}]' ;;
    blocked) echo '[]' ;;
    *) exit 2 ;;
esac
""")
        fake.chmod(0o755)
        self.env.update(PATH=f"{self.repo}:{self.env['PATH']}", HISTORY="[]")
        self.helper("task-context", "p-1", "--compact", fails=True)
        history = [{"text": "First"}, {"text": "Changed decision"}]
        self.env["HISTORY"] = json.dumps(history)
        task = self.helper("task-context", "p-1", "--compact")["issue"]
        self.assertEqual(task["comments"], history)
        self.assertNotIn("comments_omitted", task)
        # A plan field that Beads leaves out must be visible when comparing with the approved work.
        self.assertIsNone(task["acceptance_criteria"])

    def test_write_projection_needs_one_complete_matching_result(self):
        # Filtering stdin must not need a live workspace or invoke a Beads write.
        row = {
            "id": "p-1", "title": "Update", "status": "closed", "close_reason": "Verified",
            "created_at": "irrelevant",
        }

        def project(payload, fails=True):
            return self.helper("task-context", "p-1", "--result", "close", stdin=payload, fails=fails)

        self.assertEqual(
            project(json.dumps([row]), fails=False),
            {"id": "p-1", "status": "closed", "close_reason": "Verified"},
        )
        for data in ([], [row, row], row, [None], [{"error": "failed"}]):
            project(json.dumps(data))
        project("not JSON")
        for field, value in (("id", "p-2"), ("status", "in_progress"), ("close_reason", " "),
                             ("close_reason", None), ("close_reason", 4)):
            project(json.dumps([{**row, field: value}]))
        del row["close_reason"]
        project(json.dumps([row]))

    def track(self):
        self.command(
            "bd", "init", "--stealth", "--non-interactive", "--init-if-missing",
            "--skip-agents", "--skip-hooks",
        )

    @unittest.skipUnless(shutil.which("bd"), "requires Beads")
    def test_claimed_task_shows_new_blocker_and_expiry(self):
        self.track()
        task, blocker = [self.command("bd", "create", title, "--silent") for title in ("Work", "Blocker")]
        selected = self.helper("task-context", task, "--compact")
        self.assertTrue(selected["in_ready"])
        self.assertFalse(selected["blocked"])
        # The dependency arrives between selection and claim. Beads still grants the claim.
        self.command("bd", "dep", "add", task, blocker)
        receipt = json.loads(self.command("bd", "update", task, "--claim", "--json"))[0]
        context = self.helper("task-context", task, "--compact")
        self.assertTrue(context["blocked"])
        self.assertEqual(context["issue"]["status"], "in_progress")
        # Claims expire only in newer Beads versions.
        self.assertEqual(context["issue"].get("lease_expires_at"), receipt.get("lease_expires_at"))
        self.command("bd", "close", blocker, "--reason", "Done")
        context = self.helper("task-context", task, "--compact")
        self.assertFalse(context["blocked"])
        self.assertFalse(context["in_ready"])
        self.command("bd", "update", task, "--status", "blocked")
        self.assertTrue(self.helper("task-context", task, "--compact")["blocked"])

    @unittest.skipUnless(shutil.which("bd"), "requires Beads")
    def test_wrapped_json_reads_errors_and_receipts(self):
        self.env["BD_JSON_ENVELOPE"] = "1"
        self.assertEqual(self.helper("preflight", fails=True)["error"], "missing_workspace")
        self.track()
        self.assertEqual(self.helper("preflight", "--plan")["total_issues"], 0)
        task = self.command("bd", "create", "Work", "--silent")
        self.assertTrue(self.helper("task-context", task, "--compact")["in_ready"])
        self.assertIn("error", self.helper("task-context", "missing-1", fails=True))
        receipt = self.command("bd", "close", task, "--reason", "Done", "--json")
        self.assertIn("data", json.loads(receipt))
        closed = self.helper("task-context", task, "--result", "close", stdin=receipt)
        self.assertEqual(closed["status"], "closed")

    @unittest.skipUnless(shutil.which("bd"), "requires Beads")
    def test_memory_named_like_the_wrapper_does_not_hide_others(self):
        self.track()
        self.command("bd", "remember", "timeout data", "--key", "data")
        for wrapped in ("0", "1"):
            with self.subTest(wrapped=wrapped):
                self.env["BD_JSON_ENVELOPE"] = wrapped
                self.command("bd", "remember", "timeout is 30", "--key", "limit")
                before = self.helper("check-changes", "--memory", "timeout")
                self.command("bd", "remember", "timeout is 45", "--key", "limit")
                self.assertEqual(self.changed(before), {"memories": ["timeout"]})

    @unittest.skipUnless(shutil.which("bd"), "requires Beads")
    def test_task_created_during_approval_is_a_change(self):
        self.track()
        saved = self.helper("check-changes", "--save", "--workspace")["since"]
        self.assertEqual(self.helper("check-changes", "--since", saved), {"changed": {}})
        first = self.command("bd", "create", "Same outcome", "--silent")
        self.assertEqual(self.helper("check-changes", "--since", saved), {"changed": {"issue_ids": [first]}})
        # Replacing one task with another keeps the total the same.
        saved = self.helper("check-changes", "--save", "--workspace")["since"]
        self.command("bd", "delete", first, "--force")
        second = self.command("bd", "create", "Same outcome again", "--silent")
        self.command("bd", "close", second, "--reason", "Already done")
        self.assertEqual(
            self.helper("check-changes", "--since", saved), {"changed": {"issue_ids": sorted([first, second])}}
        )

    @unittest.skipUnless(shutil.which("bd"), "requires Beads")
    def test_compact_revision_guards_edits_and_completion(self):
        if "--if-revision" not in self.command("bd", "close", "--help"):
            self.skipTest("installed Beads predates revision guards")
        self.track()
        task = self.command("bd", "create", "Keep stdout stable", "--silent")

        def current():
            return self.helper("task-context", task, "--compact")["issue"]

        revision = current()["revision"]
        self.command("bd", "update", task, "--acceptance", "Separate stderr")
        self.command(
            "bd", "update", task, f"--if-revision={revision}",
            "--acceptance", "Stale decision", status=13,
        )
        reviewed = current()
        self.assertEqual(reviewed["acceptance_criteria"], "Separate stderr")
        self.command(
            "bd", "update", task, f"--if-revision={reviewed['revision']}",
            "--design", "Check both streams",
        )
        self.command("bd", "update", task, "--claim")
        self.command("bd", "note", task, "Stdout verified")
        revision = current()["revision"]
        self.command("bd", "note", task, "Check stderr next")
        self.command(
            "bd", "close", task, f"--if-revision={revision}", "--reason", "Stale", status=13,
        )
        reviewed = current()
        self.assertEqual(reviewed["status"], "in_progress")
        self.assertEqual(reviewed["design"], "Check both streams")
        self.assertIn("Stdout verified", reviewed["notes"])
        self.assertIn("Check stderr next", reviewed["notes"])
        result = self.command(
            "bd", "close", task, f"--if-revision={reviewed['revision']}",
            "--reason", "Both streams verified", "--json",
        )
        closed = self.helper("task-context", task, "--result", "close", stdin=result)
        self.assertEqual(closed["close_reason"], "Both streams verified")

    @unittest.skipUnless(shutil.which("bd"), "requires Beads")
    def test_real_tracking_and_decisions(self):
        self.assertEqual(
            self.helper("preflight", fails=True)["error"], "missing_workspace"
        )
        self.track()
        self.assertEqual(self.helper("preflight")["root"], str(self.repo))
        plan = self.helper("preflight", "--plan")
        self.assertEqual(plan["total_issues"], 0)
        self.assertEqual(plan["git"], self.command("git", "status", "--short", "--branch"))
        baseline = self.helper("check-changes", "--workspace")
        self.assertEqual(baseline["workspace"], str(self.repo / ".beads"))
        self.assertEqual(self.changed(baseline), {})
        self.assertEqual(self.changed(dict(baseline, workspace="/different")), {"workspace": True})
        one, two = [
            self.command("bd", "create", title, "--silent")
            for title in ("Review", "Build")
        ]
        self.assertEqual(self.helper("preflight", "--plan")["total_issues"], 2)
        self.command("bd", "comments", "add", two, "Preserve stdout")
        context = self.helper("task-context", two)
        self.assertTrue(context["in_ready"])
        self.assertEqual(context["issue"]["comments"][0]["text"], "Preserve stdout")
        self.assertNotIn(one, json.dumps(context))
        compact = self.helper("task-context", two, "--compact")
        self.assertEqual(compact["in_ready"], context["in_ready"])
        self.assertEqual(compact["issue"]["comments"], context["issue"]["comments"])
        self.assertEqual(compact["workspace"], context["workspace"])
        self.assertEqual(compact["git"], context["git"])
        self.assertNotIn("created_at", compact["issue"])
        self.command("bd", "dep", "add", two, one)
        blocked = self.helper("task-context", two)
        self.assertFalse(blocked["in_ready"])
        self.assertFalse(self.helper("task-context", two, "--compact")["in_ready"])
        self.assertEqual(blocked["issue"]["status"], "open")
        saved = self.helper("check-changes", "--save", "--issue", two, "--memory", "timeout")
        self.assertEqual(saved["workspace"], plan["workspace"])
        self.assertEqual(self.helper("check-changes", "--since", saved["since"]), {"changed": {}})
        self.command("bd", "comments", "add", two, "Preserve stderr")
        self.command("bd", "remember", "Set timeout to 45")
        self.assertEqual(
            self.helper("check-changes", "--since", saved["since"])["changed"],
            {"issues": [two], "memories": ["timeout"]},
        )
        self.assertEqual(self.command("git", "status", "--porcelain"), "")
        # Simulate a second actor changing acceptance between selection and claim.
        selected = self.command(
            "bd", "create", "Timeout", "--type", "task", "--description", "Read",
            "--design", "CLI", "--acceptance", "30 seconds", "--silent",
        )
        initial = self.helper("task-context", selected, "--compact")
        self.assertTrue(initial["in_ready"])
        self.assertEqual(initial["issue"]["acceptance_criteria"], "30 seconds")
        self.command("bd", "update", selected, "--acceptance", "45 seconds")
        self.command("bd", "update", selected, "--claim", "--quiet")
        claimed = self.helper("task-context", selected, "--compact")["issue"]
        self.assertEqual(claimed["acceptance_criteria"], "45 seconds")
        self.assertEqual(claimed["status"], "in_progress")
        self.assertTrue(claimed["assignee"])
        # A refused claim must fail, or the read after it would look like a successful claim.
        self.command("bd", "--actor", "Other", "update", selected, "--claim", "--quiet", fails=True)
        result = self.command("bd", "close", selected, "--reason", "Verified", "--json")
        closed = self.helper("task-context", selected, "--result", "close", stdin=result)
        self.assertEqual(closed, {"id": selected, "status": "closed", "close_reason": "Verified"})
        self.env["BEADS_DIR"] = str(self.repo.parent / "override")
        self.assertNotEqual(
            self.helper("preflight", fails=True)["error"], "missing_workspace"
        )


if __name__ == "__main__":
    unittest.main()
