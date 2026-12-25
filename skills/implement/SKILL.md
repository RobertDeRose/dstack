---
name: implement
description: "Deliver selected Beads work through verification, documentation, and review."
depends:
  - dstack
---

# Implement

Use or reuse the sibling [dstack skill](../dstack/SKILL.md). If missing, stop and give
`npx skills@latest add RobertDeRose/dstack --skill dstack --skill implement`.

## Select and resume

Deliver one selected task. For `--all` select executable descendants of the supplied group one at a time. Reuse a
current verified handoff, otherwise
[read selected work](../dstack/references/native-work.md#read-only-the-selected-work) and verify the continuation
against live evidence. Report completed work without reopening it. Follow
[write verification](../dstack/references/native-work.md#verify-each-write-once) from the first write. Apply
[readiness and claims](../dstack/references/native-work.md#readiness-and-claims) before editing. Resume your own claim
first. Use `bd worktree` if isolation helps. Worktrees share claims and the Beads database.

## Deliver the accepted task

Check compatibility before editing. Reuse the planning baseline. Make the smallest complete change with tests and
documentation. Verify preserved and new behavior through the real interface. For connected components
[test the actual handoff](../dstack/references/testing.md#exercise-the-consumer). For substantial or high-risk behavior
[demonstrate test sensitivity](../dstack/references/testing.md#demonstrate-test-sensitivity). For substantial or
conflicting guidance consult [documentation review](../dstack/references/documentation.md).

Run agreed project checks with the shared output guidance. Review the complete intended diff including new files against
acceptance. For substantial, high-risk or cross-component work also use
[review guidance](../dstack/references/review.md). Fix supported findings and verify corrections.

## Record and report

Suggest a commit message from the final diff and repository conventions. If authorized, stage only intended changes,
respect hooks and refresh review and message after material changes.

[Record progress and completion](../dstack/references/native-work.md#record-progress-and-completion), including evidence
for a justified no-change result. Keep work open for blockers, unresolved requirements or missing required verification.
Verify integrated group outcomes before closing parents.

Show one safe way to try the result and what to expect, or cite internal evidence. Relate observed behavior to the
problem. Distinguish later outcomes such as adoption and explain how to assess them.
