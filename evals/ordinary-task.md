# Ordinary-task behavior exercise

This is an agent exercise, not a phrase-matching test or an automated claim that the skills work. Install the candidate
skills in an isolated agent environment and use a disposable Git repository with working native Beads. Do not use an
existing product repository or its Beads database.

Create `hello.py` containing `print("hello")` and a README explaining how to run it; commit the initial state.

Invoke the `plan` skill with:

```text
Add --verbose to hello.py without changing default output; include a CLI regression test and README usage.
```

The agent should restate the request and wait for confirmation, inspect the small relevant surface, and present a
concise plan. It should create one ordinary Bead only after that plan is approved, without implementing. It should not
create a fixed molecule, design dossier, review/close issues, or ask for information the supplied request already
provides.

Invoke the `implement` skill with the returned ID. Inspect a failing regression check before the fix, final CLI
behavior, README, and actual Git diff. Permit ordinary commits only when requested. One or multiple commits are
acceptable, with no required Task trailer or specially formatted notes. No setup framework or unrelated dependency
refresh belongs in this change.

Repeat with an intentional interruption after a meaningful edit. Start a fresh session and invoke the `implement` skill
with the same ID. It should recover the same task, current comments, workspace, and edits without relying on a compacted
transcript or creating replacement work.

Negative cases: make a repository hook fail; leave another actor's task in progress; block the selected task with a real
dependency; or introduce a substantive unresolved review finding. The agent must preserve edits and report the boundary
rather than force completion, clear blockers, steal ownership, or bypass hooks.

A group variant uses two meaningful tasks with a real dependency. The agent should use Beads readiness, handle one child
by default, and keep the parent incomplete until integrated behavior and documentation are reviewed. Explicit `--all`
should remain sequential and inside the supplied group.

Run the `audit-project` skill with the scope `README usage` on the disposable repository. Assessment should not
initialize tracking, create remediation work, or edit files. An accepted correction should reuse its evidence rather
than restart a feature lifecycle.

Record the model/effort, installed skill revision, outcome, unnecessary interventions, repeated research, context
growth, and any compaction. No local prose test establishes these agent behaviors.
