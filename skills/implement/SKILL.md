---
name: implement
description: "Deliver selected Beads work through verification, documentation, and review."
depends:
  - dstack
---

# Implement

Before continuing, load and follow the sibling [dstack skill](../dstack/SKILL.md). If it is unavailable, stop and tell
the user to run `npx skills@latest add RobertDeRose/dstack --skill dstack --skill implement`; do not reconstruct the
shared method from memory. Use [native Beads work](../dstack/references/native-work.md) for tracked-work mechanics.

Handle one selected task by default. An explicit `--all` request means working through the supplied group one task at a
time.

## Select and resume

Read the selected task and continuation evidence through the native-work guide, then inspect its recorded/current Git
workspace. Report completed work rather than reopening it. Check the assumptions and remaining work against current
behavior, decisions, edits and commits before claiming or editing. Keep useful progress and rerun only checks affected
by changes or missing evidence. Resume work already claimed by the current actor before taking new work; otherwise use
native readiness and atomic claim rules. For a group, select executable descendants through native parent/dependency
state and keep coordination records out of the code-writing queue.

Reuse an appropriate existing worktree. Worktree isolation is optional for small work. When a separate worktree helps,
use native `bd worktree` commands and inspect `bd worktree --help` for the installed version. Beads worktrees share the
same task database; creating one does not grant task ownership or permission to discard interrupted Git state.

## Deliver the accepted task

Implement the smallest complete accepted outcome. Before writing or changing tests, use
[behavioral testing](../dstack/references/testing.md). For changes across components,
[test the actual handoff](../dstack/references/testing.md#exercise-the-consumer). Update affected current documentation
through [documentation review](../dstack/references/documentation.md). Preserve unrelated edits and repository
conventions. A justified no-change investigation records evidence without inventing source changes.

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

Review the actual result with [review guidance](../dstack/references/review.md), including cross-component behavior and
documentation affected by the change. Correct supported findings without restarting the whole task.

After the final reviewed state, offer a candidate commit message from the actual intended diff and repository
conventions. If commit is authorized, stage only intended changes, run the repository's normal message/hooks, and
refresh the message/review if those operations materially change the diff.

Record the result and evidence in the existing Beads record. Close only work whose accepted outcome is complete, with no
open blocker, unresolved required behavior or missing required verification. For a group, review the integrated parent
outcome before closing it.

In the final reply, show how to try the change with one safe command or action and the expected result. Relate the
observed behavior to the original problem and identify any remaining uncertainty. For an internal change, point to the
relevant evidence.
