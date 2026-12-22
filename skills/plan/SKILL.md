---
name: plan
description: "Create durable Beads records based on the user's request."
depends:
  - dstack
---

# Plan

## Preflight

Run these checks before planning.

1. Did the user provide a request?

   If not, stop and ask the user to invoke the `plan` skill with the change they want.

2. Run `git rev-parse --show-toplevel`.

   If it fails, stop and tell the user the current directory is not inside a Git repository.

3. Run `bd --version` and require Beads version 1.2.2 or newer.

   If `bd` is unavailable, its version cannot be parsed, or the version is older than 1.2.2, stop and report the exact
   detected condition. Compare the semantic version numerically, not lexicographically.

4. Run `bd where --json`.

   If it fails, stop and tell the user that Beads has not been initialized for this repository.

If any preflight command or condition fails for any reason, stop and report exactly what failed.

Do not initialize, install, upgrade, migrate, or repair Git or Beads during preflight.

## Step 1 — Confirm the user's intent

If the user included explicit references to this codebase or another source, perform only the narrow information-only
review needed to understand what those references are. Examples include file paths, symbols, Beads IDs, issues, pull
requests, commits, or URLs.

Do not begin general repository research yet.

Using the user's input, restate what you believe the user wants:

- the outcome they want;
- the intended scope of the change;
- whether the request appears to be a new feature, bug fix, targeted enhancement, or feasibility spike.

Use concise wording appropriate to the request. For example:

> This appears to be a targeted enhancement to the existing reporting path rather than a new subsystem. Is that correct?

If the affected area is not established, ask one useful targeting question such as:

> Do you know which area of the codebase this should affect, or should I locate the relevant implementation myself?

Do not ask for information the user already provided.

Prompt the user to confirm or correct your understanding and stop.

If the user provides clarification, append it to their original request and restart Step 1 using the combined input.

Do not continue to Step 2 until the user confirms your understanding.

## Step 2 — Load the shared workflow

Load and follow the sibling [dstack skill](../dstack/SKILL.md). If it is unavailable, stop and tell the user to run
`npx skills@latest add RobertDeRose/dstack --skill dstack --skill plan`; do not reconstruct the shared method from
memory. Then load [planning tools](../dstack/references/planning-tools.md).

## Step 3 — Gather the planning context

Gather the context appropriate to the confirmed request.

### New feature

Determine:

- the existing behavior or interfaces the feature must integrate with;
- whether the feature crosses multiple components, responsibilities, or existing features;
- whether an existing mechanism can be extended instead of introducing a parallel one;
- compatibility requirements for externally consumed APIs, libraries, data, configuration, or behavior.

Gather enough context to define the smallest complete implementation boundary.

### Bug fix

Determine the smallest area that can correctly fix the defect while investigating deeply enough to avoid regressions or
missed edge cases.

Trace the relevant code paths and meaningful branches to determine:

- where the observed behavior originates;
- what callers or downstream behavior it affects;
- whether the defect is isolated;
- whether the reported defect is a symptom of a larger problem.

If the defect results from a broader design problem, gather enough evidence to explain that clearly to the user. Do not
automatically expand the requested fix into a redesign.

### Targeted enhancement

Determine the smallest change needed to add the requested behavior without introducing unnecessary side effects or
regressions.

Trace the relevant paths and meaningful branches to understand interactions with existing behavior.

For externally consumed libraries, APIs, protocols, data formats, configuration, or other public interfaces, prefer a
backward-compatible design unless the user's confirmed intent explicitly permits a breaking change.

### Feasibility spike

Gather only enough context to:

- determine feasibility directly from the current design; or
- define the minimum experimental change needed to answer the feasibility question.

Do not turn a feasibility spike into a production implementation plan unless that is the confirmed user intent.

### Generally prefer

Start with:

- the relevant user-facing entry point or interface;
- the implementation that owns the behavior;
- directly related tests;
- current documentation for the affected behavior;
- existing Beads decisions or work that materially constrain the result;
- repository-owned formatting, linting, pre-commit hook, build, and test commands.

Follow concrete dependencies only when they affect scope, design, compatibility, or verification.

Record conclusions and useful locations rather than research history. The planning context should allow a future fresh
session to realign quickly without rediscovering the same facts.

## Step 4 — Build and review the plan

Build the smallest complete plan that satisfies the confirmed intent.

The user does not need an elaborate prose document. Present a concise, ordered outline stating:

- what behavior will change;
- what validation will be performed.

Documentation changes belong in the behavior/task outline when documentation is affected.

Do not pre-write the implementation.

### Engineering review

Before presenting the plan, review it against every constraint below.

**DRY** — Do not introduce duplicate responsibilities, duplicate sources of truth, or repeated task work.

**KISS** — Prefer the simplest complete approach that satisfies the confirmed outcome.

**YAGNI** — Do not add infrastructure, abstractions, extensibility, migrations, tooling, cleanup, or unrelated
improvements that the confirmed outcome does not require.

**Separation of Concerns** — Keep responsibilities in the component that owns them and keep task boundaries aligned with
distinct responsibilities or independently useful outcomes.

**Documentation** — Treat documentation as part of the deliverable. Include the smallest documentation change required
for affected users and maintainers. User-visible behavior, interfaces, setup, and operations must include appropriate
end-user documentation. If there is genuinely no documentation impact, state that explicitly.

**Quality and verification** — Use the repository's existing formatting, linting, pre-commit hooks, build, and test
paths. Verification should exercise the behavior being changed rather than re-validating that implementation text or
private structure remained unchanged.

If the repository lacks any of these project-wide foundations:

- established documentation;
- tests;
- pre-commit hooks for formatting and linting;

do not silently add them to an unrelated plan. Note the missing foundation separately and recommend the `setup-project`
skill before the `implement` skill if the user wants those conventions established first.

Remove unnecessary work from the plan before presenting it.

### Review loop

Present the concise plan and ask the user to approve it or request changes.

Do not create or modify Beads records yet.

If the user approves the plan, continue to Step 5.

If the user requests changes:

1. Save the current plan to a temporary file outside the repository if it has not already been saved.
2. Tell the user the exact file path.
3. Tell the user they may either:
   - edit the file directly and tell you when they are finished; or
   - tell you what changes they want you to make.

If the user edits the file directly and says they are finished, read the edited file and treat its contents as the
approved plan supplied to Step 5.

If the user asks you to make changes, edit the temporary file directly, present the updated concise plan, and restart
the Review loop.

Do not proceed to Step 5 until the user has approved the current plan.

## Step 5 — Create durable Beads records

Record the approved plan as durable Beads work using the planning tools loaded in Step 2.

When the confirmed request refines existing Beads work, update the record that already owns the outcome instead of
creating a duplicate. Preserve its ID, history, completed work, and accepted decisions. Create new records only for
outcomes no existing record owns.

Use the issue type from the planning tools that matches the actual work.

When an epic is justified because a feature is cross-cutting or the outcome requires substantial independently useful
sub-work, give each child the issue type appropriate to that child.

A bounded change should normally remain one issue with a concise ordered implementation checklist.

Create separate tracked work only when the pieces represent independently useful or independently verifiable outcomes,
or when a real dependency requires separate state.

Do not create issues merely to represent planning, approval, review, implementation, or closeout stages.

Use ordinary Beads fields consistently:

- `description`: confirmed outcome, scope, and behavior that must remain unchanged;
- `design`: approved approach, affected areas, and concise implementation sequence;
- `acceptance`: observable completion criteria, documentation expectations, and required verification;
- `notes` or comments: confirmed decisions, useful evidence locations, unresolved facts, and handoff context.

Do not duplicate the same information across fields.

When a temporary plan file was used during review, create the Beads records from the final approved contents of that
file rather than reconstructing an earlier version from conversation history.

After the records are created, present a compact handoff containing:

- the primary Beads ID;
- a short description of what was created;
- `bd show <id> --json` as the command the user can use to inspect the work.

Then recommend the `implement` skill with the primary ID, or the `setup-project` skill first when a missing foundation
noted during the engineering review should be established before implementation.

Plan approval authorizes creation of the durable planning records only.

Never invoke or load the `implement` skill automatically. Implementation requires a separate explicit user invocation.
