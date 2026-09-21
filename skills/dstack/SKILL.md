---
name: dstack
description: "Shared engineering method and deterministic reference routing for dstack skills."
---

# dstack

Beads owns tracked work and decisions. Git owns repository state. Project tools own formatting, linting, hooks, builds,
tests, and documentation. The host owns agent execution. dstack supplies a consistent engineering workflow without
mirroring those responsibilities in another state system.

Use Beads only through the public `bd` CLI. Do not read, parse, edit, or infer current state from `.beads` storage.
Use current accepted user intent and durable Beads decisions as workflow authority; conversation history is supporting
context, not durable state.

Documentation is part of the delivered product. Preserve enough accepted intent, decisions, evidence locations, and
verification expectations in Beads that a fresh session can realign without replaying the previous conversation.

A selected skill authorizes only that skill's operation. Planning does not authorize implementation. Review does not
authorize mutation. Implementation does not authorize commit, push, merge, publish, or deployment unless the user has
separately authorized those actions.

## Reference routing

Use the route for the active dstack skill exactly. Do not choose additional shared references merely because they appear
related to the request.

### `plan`

Load, in this order:

1. [Planning tools](references/planning-tools.md)
2. [Behavioral testing](references/testing.md)
3. [Documentation review](references/documentation.md)

### `implement`

Load, in this order:

1. [Native Beads work](references/native-work.md)
2. [Behavioral testing](references/testing.md)
3. [Documentation review](references/documentation.md)
4. [Review guidance](references/review.md)

### `review-plan`

Load, in this order:

1. [Native Beads work](references/native-work.md)
2. [Review guidance](references/review.md)
3. [Behavioral testing](references/testing.md)
4. [Documentation review](references/documentation.md)

### `audit-project`

Load, in this order:

1. [Documentation review](references/documentation.md)
2. [Review guidance](references/review.md)
3. [Native Beads work](references/native-work.md)

### `setup-project`

Load, in this order:

1. [Behavioral testing](references/testing.md)
2. [Documentation review](references/documentation.md)

Then use the recipe selected by `setup-project` from its own `references/recipes/` directory.

## Explicit conditional references

Load [assignments](references/assignments.md) only when the active skill explicitly delegates work to another agent.
Load [Pi execution](references/pi.md) only when the active skill explicitly uses Pi-specific execution behavior.

Do not infer another workflow transition from the current skill's completion. Report the next recommended skill or
command and stop unless the user explicitly requested that next operation.
