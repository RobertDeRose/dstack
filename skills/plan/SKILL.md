---
name: plan
description: "Turn a request into an approved, verifiable plan in Beads and hand off authorized work."
depends:
  - dstack
---

# Plan

Follow the five steps in order. The user confirms intent before repository research and approves the plan before any
task is created or changed. Keep simple requests brief.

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

Briefly restate the scope and kind of change, who is affected, the problem and what observable result would count as
success. Use what is known. Avoid inventing users or metrics. Include a clarifying question only if the answer would
change the plan. Look only at explicitly referenced sources, just far enough to understand the request. Locate any
unknown implementation details in Step 3.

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

- Check whether the proposed solution addresses the problem. If an existing feature, a smaller fix or no code change
  would serve users better, show the evidence and recommend that approach for approval.
- Keep externally consumed interfaces, data, and configuration backward compatible unless the confirmed intent permits a
  breaking change.
- For a bug, trace where the behavior originates and what it affects. When it is a symptom of a broader design problem,
  explain that to the user rather than expanding the fix into a redesign.
- For a feasibility spike, answer the feasibility question from the current design or with the minimum experiment. It
  becomes a production plan only when that is the confirmed intent.

Keep conclusions and useful locations rather than research history, so a fresh session can realign without rediscovering
them.

## Step 4 — Build and review the plan

Present a short ordered plan connecting the problem and proposed change. Before approval, say what observable result
proves success, what must keep working and which realistic failure the checks must catch. When a request crosses
components, identify where it could be lost and how to observe its effect downstream. Keep these checks in the plan.
Cover compatibility risks and material tradeoffs without pre-writing the implementation. Separate what can be verified
now from any product effect that needs later observation.

Before presenting it, review the plan against the shared method's KISS, YAGNI, separation of concerns, and DRY, and
remove work the confirmed outcome does not require. Two points are specific to planning:

- Documentation is part of the deliverable. Include the smallest documentation change that affected users and
  maintainers need, or state that there is no documentation impact.
- Verification uses the repository's existing checks and exercises the changed behavior. When the repository lacks
  established documentation, tests, or formatting and linting hooks, note the gap and recommend the `setup-project`
  skill rather than adding that foundation to this plan.

Ask the user to approve, approve and implement, or request changes, then stop. Plain approval authorizes recording only.
Implementation needs an explicit request covering the approved scope. Accept natural wording and respect any limits. If
the user wants to edit the plan, offer a file outside the repository. Present revisions for approval.

## Step 5 — Create durable Beads records

Recheck the evidence behind the approved plan before writing, as the shared method requires. If it no longer holds,
present the material difference for a decision. Otherwise record and verify the approved plan with the planning tools.

When the request refines existing Beads work, update the record that already owns the outcome and preserve its ID,
history, completed work, and accepted decisions. Create new records only for outcomes no existing record owns. A bounded
change is normally one issue with a concise ordered checklist. Separate issues are for independently useful or
verifiable outcomes or a real dependency, not for stages such as planning, review, or closeout.

Each field holds different information:

- Use `description` for the affected users, problem, confirmed outcome, scope and behavior to preserve.
- Put the approved approach, affected areas and concise implementation sequence in `design`.
- Capture observable success criteria, the failure to detect, required checks and documentation in `acceptance`.
- Keep decisions, evidence locations, open questions, any later observations and handoff context in `notes` or comments.

Give the primary Beads ID, a brief summary and `bd show <id> --json` to inspect it. For recording alone, recommend the
next skill and stop. With explicit implementation authorization, continue directly through the sibling `implement` skill
with that ID. Its normal selection and readiness rules apply. If it is missing, give the ID and instructions to install
`dstack` and `implement` together and resume.
