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
review, prepared assignments, native Beads work, planning tools, and optional Pi execution.

The five task skills declare a `dstack` dependency and contain only their own transformation:

- `setup-project`: requirements and repository context -> approved maintainable scaffold.
- `plan`: intent or existing work -> smallest useful tracked work.
- `implement`: selected tracked work -> delivered, verified, reviewed result.
- `review-plan`: proposed approach -> supported revision or no-change review.
- `audit-project`: current documentation/behavior -> bounded recommendation.

The dependency metadata documents the relationship for skill installers. Each task skill also checks that its sibling
`dstack` skill is available so agents do not silently reconstruct shared policy when dependency resolution is absent.

## Scripts and native tools

A skill may eventually own `scripts/` when a repeatable operation benefits from one deterministic implementation. A
script must stay narrow and use native tools rather than mirror their state. The current skills need no bundled scripts:
Beads already provides task operations and `bd worktree`, Git owns repository operations, and target projects own their
checks.

## Context and continuation

Bounded work stays direct. Distinct research or independent review can use a fresh context with a prepared assignment
when the isolation materially helps. The lead retains scope and integration responsibility; workers do not inherit the
lead transcript or recursively create more workers.

Continuation comes from live Beads and Git state plus concise evidence in the existing task, not from dStack-owned
recovery data. Audit assessment is read-only and creates no tracking state until the user authorizes remediation.
