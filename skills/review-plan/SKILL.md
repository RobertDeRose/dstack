---
name: review-plan
description: "Review an existing plan and recommend the smallest useful revision."
depends:
  - dstack
---

# Review plan

Before continuing, load and follow the sibling [dstack skill](../dstack/SKILL.md). If it is unavailable, stop and tell
the user to run `npx skills@latest add RobertDeRose/dstack --skill dstack --skill review-plan`; do not reconstruct the
shared method from memory. Use [review guidance](../dstack/references/review.md).

Read the selected plan, accepted constraints, relevant decisions, and existing evidence.

Investigate only material unresolved questions. Apply the shared need and architecture checks to the proposed approach.
Check that the plan describes observable success and separates required verification from later feedback. Check
dependencies, preserved behavior and affected readers through
[documentation review](../dstack/references/documentation.md).

Return supported findings, uncertainty, and the smallest useful revision. If the user authorizes changing the recorded
plan, then use [native Beads work](../dstack/references/native-work.md) to update the existing work while preserving
IDs, history, scope, and completed outcomes. Plan review is optional: the `implement` skill can run with or without it.
