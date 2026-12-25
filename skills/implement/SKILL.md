---
name: implement
description: "Deliver selected Beads work through verification, documentation, and review."
depends:
  - dstack
---

# Implement

Use the sibling [dstack skill](../dstack/SKILL.md) and the applicable sections of
[native Beads work](../dstack/references/native-work.md). Reuse loaded guidance. If the shared skill is missing, stop
and give `npx skills@latest add RobertDeRose/dstack --skill dstack --skill implement`.

Handle one selected task by default. An explicit `--all` request means working through the supplied group one task at a
time.

## Select and resume

For immediate delivery, continue from the verified plan, task, readiness and Git evidence while current. On a fresh
start, read the selected task and continuation evidence through the native guide. Check assumptions against current
behavior, decisions, edits and commits before claiming or editing. Report completed work without reopening it. Resume
the current actor's work first. Apply native readiness and atomic claim rules to new work. For groups, select executable
descendants only.

Reuse an appropriate existing worktree. Worktree isolation is optional for small work. When a separate worktree helps,
use native `bd worktree` commands and inspect `bd worktree --help` for the installed version. Beads worktrees share the
same task database; creating one does not grant task ownership or permission to discard interrupted Git state.

## Deliver the accepted task

Apply the shared compatibility check before editing. Reuse a current baseline from planning. Deliver the smallest
complete outcome with tests and documentation. For changes across components,
[test the actual handoff](../dstack/references/testing.md#exercise-the-consumer). Use the same guide for uncertain test
coverage and [documentation review](../dstack/references/documentation.md) for substantial or conflicting guidance.
Record evidence for a justified no-change result.

For substantial or high-risk behavior changes, demonstrate that a focused test catches the planned failure. Use a
reproducing regression if available. Otherwise, when practical, introduce one realistic defect in a disposable copy of
the change. Prefer breaking the connection between components. Run the test unchanged, confirm it fails for the intended
reason and passes on the intact version. If it stays green, strengthen the test and repeat. Never disturb the user's
edits. Record the result or the specific limit with the other verification evidence.

Run the agreed project-owned checks for the resulting state. Exercise the affected user's path against the accepted
success criteria, including behavior to preserve. Distinguish what the evidence demonstrates from effects that need
later observation, such as adoption or fewer support requests. Explain how to assess those effects within the user's
constraints.

## Review and record the result

Review every result against the shared checks. For substantial, high-risk or cross-component work, also follow
[review guidance](../dstack/references/review.md). Correct supported findings and rerun affected checks.

After the final reviewed state, offer a candidate commit message from the actual intended diff and repository
conventions. If commit is authorized, stage only intended changes, run the repository's normal message/hooks, and
refresh the message/review if those operations materially change the diff.

Record the result and evidence in the existing Beads record. Close only work whose accepted outcome is complete, with no
open blocker, unresolved required behavior or missing required verification. For a group, review the integrated parent
outcome before closing it.

In the final reply, show how to try the change with one safe command or action and the expected result. Relate the
observed behavior to the original problem and identify any remaining uncertainty. For an internal change, point to the
relevant evidence.
