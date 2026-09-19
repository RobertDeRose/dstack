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

Handle one selected task by default. An explicit `--all` request means sequential execution inside the supplied group,
not unrelated work or parallel writers.

## Select and resume

Read the selected task and continuation evidence through the native-work guide, then inspect its recorded/current Git
workspace. Report completed work rather than reopening it. Resume work already claimed by the current actor before
taking new work; otherwise use native readiness and atomic claim rules. Do not take another actor's work or bypass
blockers. For a group, select executable descendants through native parent/dependency state and keep coordination
records out of the code-writing queue.

Reuse an appropriate existing worktree. Worktree isolation is optional for small work. When a separate worktree helps,
use native `bd worktree` commands and inspect `bd worktree --help` for the installed version. Beads worktrees share the
same task database; creating one does not grant task ownership or permission to discard interrupted Git state.

## Deliver the accepted task

Implement the smallest complete accepted outcome using the shared direct/delegated method. A delegated implementer gets
a prepared assignment rather than the lead transcript. Before writing or changing tests, use
[behavioral testing](../dstack/references/testing.md). Update affected current documentation through
[documentation review](../dstack/references/documentation.md). Preserve unrelated edits and repository conventions. A
justified no-change investigation records evidence rather than inventing source changes.

Run the agreed project-owned checks for the resulting state. Failed or unavailable required checks remain visible; they
do not become passes because the implementation is otherwise complete.

## Review and record the result

Review the actual result with [review guidance](../dstack/references/review.md), including cross-component behavior and
documentation affected by the change. Correct supported findings without restarting the whole task; unresolved material
intent returns to the user.

After the final reviewed state, offer a candidate commit message from the actual intended diff and repository
conventions. If commit is authorized, stage only intended changes, run the repository's normal message/hooks, and
refresh the message/review if those operations materially change the diff. Review does not authorize commit, push,
merge, or deployment.

Record the delivered outcome, verification limits, remaining work, and next action in the existing Beads record. Close
only work whose accepted outcome is complete; never force completion past blockers or unresolved required behavior. For
a group, review the integrated parent outcome before closing it. Stop after one task unless `--all` was requested.
