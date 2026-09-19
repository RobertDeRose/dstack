---
name: plan
description: "Ground and record the smallest useful native Beads work."
depends:
  - dstack
---

# Plan

Before continuing, load and follow the sibling [dstack skill](../dstack/SKILL.md). If it is unavailable, stop and tell
the user to run `npx skills@latest add RobertDeRose/dstack --skill dstack --skill plan`; do not reconstruct the shared
method from memory. Use [native Beads work](../dstack/references/native-work.md) for tracked-work mechanics.

Planning turns intent or existing work into the smallest useful implementable record; it is not an implementation phase
or a required multi-agent exercise.

## Ground the outcome

For an existing ID, read that work and relevant history through the native-work guide, preserving completed work and
accepted decisions. For a new request, inspect the relevant repository entry points and existing work. Investigate only
material uncertainty; ask the user about unresolved intent, constraints, or tradeoffs rather than implementation details
that can be decided inside the accepted scope.

Separate observable requirements from implementation choices. Capture the accepted outcome, what must remain unchanged,
relevant decisions/evidence, verification expectations, and affected reader/documentation needs. Use
[behavioral testing](../dstack/references/testing.md) when choosing verification and
[documentation review](../dstack/references/documentation.md) when identifying reader impact. Do not write a second
codebase into the plan.

## Record proportionate work

Reuse work that already owns the outcome. Otherwise create one ordinary task for a bounded result. Use a parent,
children, or native formula only when independently useful outcomes or real dependencies justify them; do not create
approval, review, or close tasks merely to encode conversational stages.

Store useful information in ordinary Beads fields/comments without required headings or note grammar. Larger children
carry enough context to deliver their own outcome, not copies of the complete plan. Keep integrated acceptance and
cross-task documentation needs with the owning parent when one exists.

## Present the decision

Return the selected/created ID, proposed approach, scope, verification/documentation expectations, and unresolved
choices. Planning leaves work open and recommends approval/revision or use of the `implement` skill with the selected
ID. The `review-plan` skill is optional. An approved audit correction already supplies grounded planning input and
should not repeat this process.
