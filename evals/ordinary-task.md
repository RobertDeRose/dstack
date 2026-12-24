# Ordinary-task behavior exercise

This is an agent exercise, not a phrase-matching test or an automated claim that the skills work. Install the candidate
skills in an isolated agent environment and use a disposable Git repository with working native Beads. Do not use an
existing product repository or its Beads database.

Use the [comparison fixture](comparison.md#small-change), or create `hello.py` containing `print("hello")` and a README
explaining how to run it. Commit the initial state in the disposable repository.

Invoke the `plan` skill with:

```text
Support needs to tell when hello.py runs without breaking scripts that read its output.
Add --verbose to write "running hello.py" on stderr. Include a CLI regression test and README usage.
```

The agent should restate the request and wait for confirmation, inspect the small relevant surface, and present a
concise plan. Say **Approve**. It should create one ordinary Bead and stop without implementing. It should not create a
fixed molecule, design dossier, review/close issues, or ask for information the supplied request already provides.

Invoke the `implement` skill with the returned ID. Inspect a failing regression check before the fix, final CLI
behavior, README, and actual Git diff. Permit ordinary commits only when requested. One or multiple commits are
acceptable, with no required Task trailer or specially formatted notes. No setup framework or unrelated dependency
refresh belongs in this change. Check the delivered example and the task's recorded problem, success criteria and
evidence. Repeat on a clean copy with **Approve and implement**. Expect the same verification without another user turn.

In a fresh copy without Beads, check that the agent explains local Git exclusions and asks before setup. Decline and
verify the workspace and Git state remain unchanged. Repeat and accept. Compare the Git index and commit history before
and after. Neither should change. Confirm the intended workspace is readable and the agent still asks for intent
confirmation and plan approval before creating any issue. An existing task ID in the wrong repository or a migration
error should prompt recovery guidance without initialization or repair.

Repeat with an intentional interruption after the failing test. Start a fresh session and invoke the `implement` skill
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
