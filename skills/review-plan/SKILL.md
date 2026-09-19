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

Read the selected plan, accepted constraints, relevant decisions, and existing evidence. This reviews a proposed
approach, not code that has not been written.

Investigate only material unresolved questions. Evaluate whether the intended outcome is complete, responsibilities are
well placed, dependencies are real, unchanged behavior is preserved, verification is meaningful, and affected readers
are covered through [documentation review](../dstack/references/documentation.md). Apply KISS, YAGNI, separation of
concerns, and DRY as judgment, not report categories or quotas for findings.

Return supported findings, uncertainty, and the smallest useful revision. A sound plan may need no changes. Do not
initialize Beads, duplicate tasks, or implement. If the user authorizes changing the recorded plan, then use
[native Beads work](../dstack/references/native-work.md) to update the existing work while preserving IDs, history,
scope, and completed outcomes. The `implement` skill is an available next action, not another required approval stage.
