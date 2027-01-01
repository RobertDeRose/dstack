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
    scripts/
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

The agent loads the shared method before deciding which approvals apply. For routine work the initial request can
confirm intent by specifying scope, expected behavior and constraints. Decisions about shared or persistent state and
interactions between components are consequential, even when the change is easy to revert. Ambiguous, exploratory or
consequential work needs a separate confirmation before research. The user can also request that pause. If investigation
reveals a material risk or scope change, the agent confirms the new understanding before continuing. A proposal-only
request ends with the proposal. Local Beads setup needs separate permission. An explicit request to implement a clear,
reversible, low-risk change authorizes recording and delivery within that scope. A requested review pauses at the named
stage. Approving a routine plan then resumes delivery if already authorized. Without delivery authorization, approval
ends with the task ID.

For immediate delivery, `implement` reuses the verified task, Git state and native readiness from `plan` while current.
The same ownership, readiness and scope rules apply on resume with fresh evidence. Successful Beads mutation results can
verify the affected fields directly. Before editing, compare the claimed task's scope, design and acceptance with the
approved task. Refresh missing fields and resolve material changes before continuing.

Behavior-driven development connects the steps. The agent records examples of the starting situation, user action and
observable outcome in the task's acceptance criteria. It carries these examples through tests, instructions and review,
including behavior to preserve and unwanted effects to rule out.

Engineering discipline guides the choice of design. Keep the simplest design that covers the examples (KISS), give each
rule a single source of truth (DRY), leave out speculative extensions (YAGNI) and separate responsibilities that change
independently. For example, a command and an editor can reuse the same configuration validator while presenting errors
in different ways.

Planning starts by checking what the user can already do. If an existing option solves the whole problem, the agent
shows how to use it and creates no task unless the user wants tracked follow-up. For consequential architecture choices
the plan compares viable approaches under the same constraints and records the deciding tradeoff in Beads after
approval. Before approval the plan identifies observable success, behavior to preserve and a realistic failure the
checks should detect.

For changes to a public interface, configuration or stored data, the agent selects existing inputs that could change
meaning. It checks them on the original version and replays them after the change. A regression test can use an old
client's request or a file from an earlier release. The agent reports an unavailable baseline as a limit on the
compatibility claim.

For work that changes persistent state, compare how the proposed design and an alternative handle an interrupted update,
a competing edit and a first run. Explain what remains usable at each failure point and which constraint would change
the recommendation.

Delivery exercises the user path against the accepted criteria. For changes spanning components, the test follows the
request through the code that connects them. For substantial or high-risk behavior changes, the agent verifies that a
focused test fails on the intended defect and passes on the correction. An existing reproducer can supply that evidence.
Otherwise the agent uses a disposable copy when practical and reports any verification limits.

## Scripts and native tools

The shared skill's [read-only helpers](../reference/skills.md#read-only-helpers) combine prerequisite checks, collect
one task's context and compare selected evidence across an approval. The caller retains a short reference to private
temporary evidence or the inline comparison input for that decision. The helpers store no persistent project state.
Beads owns readiness, claims, task updates and `bd worktree`. Git owns repository operations and target projects own
their checks.

Group independent planning reads after confirming intent. Preflight reuses the native status summary so an empty tracker
needs no separate listing. During uninterrupted delivery the verified claim supplies ownership and scope evidence until
there is reason to refresh it. Before closing, review the current task, blockers and comments. Use the reviewed issue
revision for edits to the plan and for closure. Beads can reject a stale write, but comments and dependency changes need
separate checks. Append a handoff with `bd note` when leaving unfinished work for someone else.

For an authorized, verbose check, [check-output](../reference/skills.md#check-output) runs the supplied command once and
saves its output. The project command determines success. An excerpt helps locate failures and cannot establish test
coverage or authorize further actions.

## Context and continuation

Load each task skill when its step is authorized. Read only the reference section needed for the current decision. Start
at a symbol or caller and trace the relevant value into the consumer. Expand the search if the surrounding
implementation could change the conclusion. Reuse the resulting locations and findings at handoff.

For a single new routine task, the skill entry files cover planning, tracking, behavioral checks, documentation and
review. Use compact task evidence while it is sufficient. A regression test and a before/after check can demonstrate the
fix without introducing a deliberate fault. Consult the relevant guide for exceptions such as an existing plan,
incomplete task evidence, substantial reader guidance or work involving multiple components. Reuse findings and checks
while their inputs remain current. Keep lengthy output in logs for focused inspection. Independent reviewers get the
agreed requirements, including decisions made in conversation, the change and the underlying evidence. The lead
withholds the implementer's reasoning and verdict until the reviewer has formed an independent judgment. The lead
retains scope and integration responsibility. Workers do not inherit the lead transcript or recursively create more
workers.

Continuation comes from live Beads and Git state plus concise evidence in the existing task, not from dStack-owned
recovery data. Audit assessment is read-only and creates no tracking state until the user authorizes remediation.
