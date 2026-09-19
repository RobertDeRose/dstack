---
name: audit-project
description: "Assess documentation and behavior, then recommend the smallest justified correction."
depends:
  - dstack
---

# Audit project

Before continuing, load and follow the sibling [dstack skill](../dstack/SKILL.md). If it is unavailable, stop and tell
the user to run `npx skills@latest add RobertDeRose/dstack --skill dstack --skill audit-project`; do not reconstruct the
shared method from memory. Use [documentation review](../dstack/references/documentation.md) for reader-focused
evidence.

Assessment is read-only: do not edit source, create or change Beads work, install policy/tools, publish, deploy, or
contact production merely because an audit was requested.

## Follow the reader journey

Start from the requested audience and documentation entry point. Trace material claims into relevant implementation,
tests, generated reference, and accepted decisions. Keep bounded work direct; use a prepared research assignment only
when a fresh context materially helps. Read existing tracked history through native `bd` commands when useful, but do
not create or repair tracking state simply to obtain it.

Use the documentation guide for safe evidence and reader-focused checks. Execute only checks that materially resolve the
assessment; distinguish inspected behavior from executed behavior and state unavailable evidence.

## Reconcile and recommend

Identify supported factual discrepancies and reader-usability problems. Determine whether each belongs in code,
documentation, or an unresolved decision. Keep historical/superseded material and optional preventive improvements
separate from current defects.

Give the expectation, observation, reader impact, evidence locations, smallest complete correction, and material
uncertainty in ordinary prose. Group common causes, state actual coverage, and stop when the requested assessment
supports a useful decision rather than expanding into an unrelated project review.

When action is warranted, end with the smallest recommended correction and its exclusions, then ask whether to approve
or revise it. Assessment-only prohibits acting, not making that recommendation. With no supported correction, say so for
the inspected scope without manufacturing work.

If remediation is approved, then load [native Beads work](../dstack/references/native-work.md), reuse or create only the
selected bounded work, carry this audit's evidence forward, and continue with the `implement` skill when implementation
is authorized. Do not rerun `plan` or `review-plan` merely to reformat the same investigation.
