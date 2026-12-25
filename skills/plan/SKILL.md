---
name: plan
description: "Turn a request into an approved, verifiable plan in Beads and hand off authorized work."
depends:
  - dstack
---

# Plan

## Preflight

Ask for the request if missing. Run the sibling [preflight](../dstack/scripts/preflight) once from the target project.
If unavailable, check `git rev-parse --show-toplevel`, `bd --version` (1.2.2+), `bd where --json` and
`bd status --json`. For missing tracking see
[workspace setup](../dstack/references/native-work.md#locate-the-workspace). Locate existing work first. Offer setup
only for a clearly absent workspace and new work. Otherwise stop on failure with cause and retry instructions. Never
repair, migrate or install tools here.

## Step 1 — Confirm the user's intent

Establish user, problem, observable outcome, scope and constraints before research. A clear request settles intent for a
bounded low-risk change. Continue in this turn. For ambiguous, exploratory or consequential work, or a requested
checkpoint, restate the goal and wait for confirmation before investigating. Ask only material questions. Confirm
corrections. Intent confirmation never approves a plan.

## Step 2 — Load the shared workflow

Use the sibling [dstack skill](../dstack/SKILL.md). If missing, stop and give
`npx skills@latest add RobertDeRose/dstack --skill dstack --skill plan`. Defer recording and delivery guidance until
authorized.

## Step 3 — Gather the planning context

Preserve Git and task state. Check Git status. For an existing ID read `bd show` and `bd comments` with the ID and
`--json`. Apply the shared investigation method to relevant callers, tests, docs, decisions and project checks. Find the
cause of a bug. Use focused safe probes. Defer full suites to delivery. If routine work proves consequential or scope,
intent or risk changes materially, pause for renewed confirmation.

For work needing approval, capture the
[baseline](../dstack/references/planning-tools.md#check-what-changed-during-approval) alongside the evidence you use.

If existing behavior suffices, demonstrate it and stop unless follow-up was requested. Leave settings unchanged.

## Step 4 — Build and review the plan

Summarize the outcome and a short ordered checklist. Lead consequential proposals with the shared comparison. Include
what happens without a change, success criteria, documentation impact and how to catch a realistic failure. Carry
concrete compatibility examples into acceptance. For connected components identify where a request could be lost and the
observable effect.

For a proposal only, respect the format and stop. Otherwise offer an external editable copy if requested. Ask for
approval, approval and implementation, or revisions. Wait. Accept natural wording. Present revisions for approval.

## Step 5 — Create durable Beads records

Only after plan approval, recheck the baseline and resolve material differences before writing. Use
[recording guidance](../dstack/references/planning-tools.md#create-durable-work-only-after-plan-approval) to record and
verify the plan. Give the primary ID, summary and `bd show <id> --json`.

Plain approval ends here. Recommend `implement`. When delivery is explicitly authorized, continue directly through the
sibling `implement` skill with that ID and current evidence. If missing, explain how to install both `dstack` and
`implement` and resume.
