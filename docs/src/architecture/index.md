# Architecture

## Responsibilities

Beads is the durable work system: tasks, dependencies, claims, decisions, comments, and completion remain there. Git is
the repository system: content, branches, worktrees, commits, and interrupted operations remain there. The target
repository defines testing, formatting, building, and documentation validation. The host agent owns model execution and
context isolation.

dStack is only the engineering method connecting those systems. It keeps semantic judgment in Agent Skills and uses
native tools for mechanics. There is no dStack runtime, task database, readiness cache, worktree abstraction, recovery
journal, document schema, or task-to-commit mapping.

## Skill layout

The repository follows the conventional multi-skill shape:

```text
skills/
  dstack/
    SKILL.md
    references/
  setup-project/SKILL.md
  plan/SKILL.md
  implement/SKILL.md
  review-plan/SKILL.md
  audit-project/SKILL.md
```

`dstack` is the shared prerequisite. Its `SKILL.md` owns the universal method: proportional work, focused investigation,
authority boundaries, and evidence reuse. Its references own deeper concerns such as behavioral testing, documentation,
review, prepared assignments, native Beads work, and planning tools.

The five task skills declare a `dstack` dependency and contain only their own transformation:

- `setup-project`: requirements and repository context -> approved maintainable scaffold.
- `plan`: user problem or existing work -> approved approach with observable success criteria in Beads.
- `implement`: selected tracked work -> delivered, verified, reviewed result.
- `review-plan`: proposed approach -> supported revision or no-change review.
- `audit-project`: current documentation/behavior -> bounded recommendation.

The dependency metadata documents the relationship for skill installers. Each task skill also checks that its sibling
`dstack` skill is available so agents do not silently reconstruct shared policy when dependency resolution is absent.

## From intent to delivery

The user confirms the intended outcome before research and approves the proposed approach before it becomes a task.
Local Beads setup requires its own permission. Plan approval can also authorize delivery. In that case `plan` passes the
verified ID to `implement`, which applies the same ownership, readiness and scope checks as a later invocation.
Recording alone ends the planning session.

A simpler existing solution may satisfy the request. Before approval the plan identifies observable success, behavior to
preserve and a realistic failure the checks should detect. Delivery checks the user path and identifies any product
effect that still needs observation. Significant changes benefit from independent review of both the proposed solution
and the assumptions behind it.

For changes spanning components, the test follows the request through the code that connects them. For substantial or
high-risk behavior changes, the agent verifies that a focused test fails on the intended defect and passes on the
correction. An existing reproducer can supply that evidence. Otherwise the agent uses a disposable copy when practical
and reports any verification limits.

## Scripts and native tools

The shared skill's [read-only helpers](../reference/skills.md#read-only-helpers) combine prerequisite checks, collect
one task's context and compare selected evidence across an approval. The caller keeps the comparison input for that
decision. The helpers store no project state. Beads owns readiness, claims, task updates and `bd worktree`. Git owns
repository operations and target projects own their checks.

## Context and continuation

Bounded work stays direct. Distinct research or independent review can use a fresh context with a prepared assignment
when the isolation materially helps. The lead retains scope and integration responsibility; workers do not inherit the
lead transcript or recursively create more workers.

Continuation comes from live Beads and Git state plus concise evidence in the existing task, not from dStack-owned
recovery data. Audit assessment is read-only and creates no tracking state until the user authorizes remediation.
