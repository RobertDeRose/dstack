---
name: plan
description: "Turn a request into an approved, verifiable plan in Beads and hand off authorized work."
depends:
  - dstack
---

# Plan

Establish intent before research. Follow Steps 1–3 to determine whether any work is needed. Use Steps 4–5 only for a
justified change or requested follow-up. Always get plan approval before creating or changing a task.

## Preflight

Check prerequisites before planning. On failure, stop and explain the cause, next safe action and how to retry. Only a
clearly missing workspace for new work has a setup path here.

1. Ask for the desired change if missing.
2. From the target project, run the sibling [preflight](../dstack/scripts/preflight) once. Resolve its path relative to
   this skill. If the helper or Python 3.9+ is unavailable, use `git rev-parse --show-toplevel`, `bd --version` (at
   least 1.2.2), `bd where --json` and `bd status --json` directly. Leave installation and upgrades to the user.
3. Only for `missing_workspace` or equivalent native evidence, help locate the original workspace for an existing ID.
   For new work read [workspace guidance](../dstack/references/native-work.md#locate-the-workspace), explain local
   exclusions and offer setup. Continue after successful authorized setup. Stop if declined. Never repair or migrate.

## Step 1 — Confirm the user's intent

Identify the affected user, problem, scope, observable result and constraints from the request. Use explicitly
referenced material only as needed to understand it. Leave implementation discovery for Step 3.

For a bounded, low-risk change, a direct request that settles the scope, expected behavior and constraints already
confirms intent. Continue in this turn and summarize the outcome with the plan. No special wording is required.

For ambiguous, exploratory or consequential work, or when the user wants a checkpoint, briefly restate the goal, ask
about any choice that changes the plan and wait for confirmation before research. Incorporate corrections and confirm
the revised understanding. Intent confirmation never approves a plan.

## Step 2 — Load the shared workflow

Use the sibling [dstack skill](../dstack/SKILL.md). Consult [planning tools](../dstack/references/planning-tools.md) for
the current step. Reuse both while current. If the shared skill is missing, stop and give
`npx skills@latest add RobertDeRose/dstack --skill dstack --skill plan`.

## Step 3 — Gather the planning context

Check Git status before research. Follow the user path to the responsible code and relevant tests, documentation,
decisions and project checks. Identify existing callers or inputs at risk. If routine work proves consequential or
research reveals a material change in risk, scope or intent, pause and confirm the new understanding before continuing.

For a bug, find the cause and affected behavior. For feasibility questions, use the smallest useful experiment.

Apply the shared need check. When existing behavior suffices, show the exact action, result and evidence. Stop without a
plan, approval request or task unless the user requested follow-up. Leave the caller's configuration alone.

## Step 4 — Build and review the plan

For routine work, give a short ordered checklist. For consequential choices, lead with the shared design comparison,
even when the user only wants a proposal. Explain what remains unresolved if the user makes no change.

State what proves success, what must keep working and which realistic failure the checks must catch. Carry relevant
compatibility examples into acceptance. For changes across components, identify where the request could be lost and how
to observe the downstream effect. Include documentation impact and distinguish product effects that need later
observation. Mention missing tooling only if it affects delivery or verification.

For a proposal only, respect the requested format and stop without asking to record or implement it. Otherwise ask the
user to approve, approve and implement, or request changes, then stop. Plain approval authorizes recording only.
Implementation needs an explicit request covering the approved scope. Accept natural wording and respect any limits.
Offer a file outside the repository if the user wants to edit the plan. Present revisions for approval.

## Step 5 — Create durable Beads records

Recheck the evidence behind the approved plan before writing, as the shared method requires. If it no longer holds,
present the material difference for a decision. Otherwise record and verify the approved plan with the planning tools.

When the request refines existing Beads work, update the record that already owns the outcome and preserve its ID,
history, completed work, and accepted decisions. Create new records only for outcomes no existing record owns. A bounded
change is normally one issue with a concise ordered checklist. Separate issues are for independently useful or
verifiable outcomes or a real dependency, not for stages such as planning, review, or closeout.

Each field holds different information:

- Use `description` for the affected users, problem, confirmed outcome, scope and behavior to preserve.
- Put the approved approach, affected areas and concise implementation sequence in `design`. Preserve consequential
  architecture decisions with the alternative considered and the deciding tradeoff.
- Capture observable success criteria, the failure to detect, required checks and documentation in `acceptance`.
- Keep decisions, evidence locations, open questions, any later observations and handoff context in `notes` or comments.

Give the primary Beads ID, a brief summary and `bd show <id> --json` to inspect it. For recording alone, recommend the
next skill and stop. With explicit implementation authorization, continue directly through the sibling `implement` skill
with that ID. Its normal selection and readiness rules apply. If it is missing, give the ID and instructions to install
`dstack` and `implement` together and resume.
