---
name: plan
description: "Create durable Beads records based on the user's request."
depends:
  - dstack
---

# Plan

Planning always follows the same five steps in order, with two points where the user decides: they confirm the intent
before repository research begins, and they approve the plan before any Beads record is created or changed. How much
each step needs depends on the request.

## Preflight

Run these checks before planning. If any fails, stop and report exactly what failed without repairing it.

1. The user provided a request. If not, ask them to invoke the `plan` skill with the change they want.
2. `git rev-parse --show-toplevel` succeeds, so the current directory is inside a Git repository.
3. `bd --version` reports Beads 1.2.2 or newer, comparing the version numerically.
4. `bd where --json` succeeds, so Beads is initialized for this repository.

## Step 1 — Confirm the user's intent

Restate what you believe the user wants: the outcome, the intended scope, and whether it is a new feature, bug fix,
targeted enhancement, or feasibility spike. Look only at sources the user explicitly referenced, such as paths, symbols,
Beads IDs, or URLs, and only far enough to understand what they are; general repository research waits until Step 3. If
the affected area is unknown, ask whether the user knows it or wants you to locate it.

Ask the user to confirm or correct this understanding and stop. A correction is combined with the original request and
confirmed again.

## Step 2 — Load the shared workflow

Load and follow the sibling [dstack skill](../dstack/SKILL.md). If it is unavailable, stop and tell the user to run
`npx skills@latest add RobertDeRose/dstack --skill dstack --skill plan`; do not reconstruct the shared method from
memory. Then load [planning tools](../dstack/references/planning-tools.md).

## Step 3 — Gather the planning context

Gather enough context to define the smallest complete change for the confirmed request. Start from the user-facing entry
point, the implementation that owns the behavior, its tests and current documentation, Beads decisions that constrain
the result, and the repository's own formatting, linting, hook, build, and test commands. Follow dependencies only when
they affect scope, design, compatibility, or verification.

- Extend an existing mechanism before introducing a parallel one.
- Keep externally consumed interfaces, data, and configuration backward compatible unless the confirmed intent permits a
  breaking change.
- For a bug, trace where the behavior originates and what it affects. When it is a symptom of a broader design problem,
  explain that to the user rather than expanding the fix into a redesign.
- For a feasibility spike, answer the feasibility question from the current design or with the minimum experiment. It
  becomes a production plan only when that is the confirmed intent.

Keep conclusions and useful locations rather than research history, so a fresh session can realign without rediscovering
them.

## Step 4 — Build and review the plan

Build the smallest complete plan that satisfies the confirmed intent, and present it as a concise ordered outline of
what behavior will change and how it will be validated. The plan describes the change without pre-writing the
implementation.

Before presenting it, review the plan against the shared method's KISS, YAGNI, separation of concerns, and DRY, and
remove work the confirmed outcome does not require. Two points are specific to planning:

- Documentation is part of the deliverable. Include the smallest documentation change that affected users and
  maintainers need, or state that there is no documentation impact.
- Verification uses the repository's existing checks and exercises the changed behavior. When the repository lacks
  established documentation, tests, or formatting and linting hooks, note the gap and recommend the `setup-project`
  skill rather than adding that foundation to this plan.

Ask the user to approve the plan or request changes, and stop. Revise and present it again until the current plan is
approved. If the user prefers to edit the plan themselves, save it to a temporary file outside the repository, give them
the path, and record the edited file's contents as the approved plan.

## Step 5 — Create durable Beads records

Record the approved plan with the planning tools loaded in Step 2.

When the request refines existing Beads work, update the record that already owns the outcome and preserve its ID,
history, completed work, and accepted decisions. Create new records only for outcomes no existing record owns. A bounded
change is normally one issue with a concise ordered checklist. Separate issues are for independently useful or
verifiable outcomes or a real dependency, not for stages such as planning, review, or closeout.

Each field holds different information:

- `description`: confirmed outcome, scope, and behavior that must remain unchanged;
- `design`: approved approach, affected areas, and concise implementation sequence;
- `acceptance`: observable completion criteria, documentation expectations, and required verification;
- `notes` or comments: confirmed decisions, useful evidence locations, unresolved facts, and handoff context.

Finish with a compact handoff: the primary Beads ID, a short description of what was created, and `bd show <id> --json`
to inspect it. Recommend the `implement` skill with that ID, or the `setup-project` skill first when a missing
foundation should be established before implementation. Plan approval covers these records only; implementation starts
when the user invokes the `implement` skill themselves.
