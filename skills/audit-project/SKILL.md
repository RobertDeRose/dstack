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

Assessment is read-only: an audit request authorizes no change to source, Beads work, or tooling.

## Follow the reader journey

Start from the requested audience and documentation entry point. Trace material claims into relevant implementation,
tests, generated reference, and accepted decisions. Read existing tracked history through native `bd` commands when
useful.

Use the documentation guide for safe evidence and reader-focused checks. Execute only checks that materially resolve the
assessment, and distinguish inspected behavior from executed behavior.

## Reconcile and recommend

Identify supported factual discrepancies and reader-usability problems. Determine whether each belongs in code,
documentation, or an unresolved decision. Keep historical or superseded material separate from current defects.

Report findings as the documentation guide describes, and stop when the requested assessment supports a useful decision
rather than expanding into an unrelated project review.

A read-only assessment still ends with a recommendation: when action is warranted, give the smallest correction and its
exclusions, then ask whether to approve or revise it.

Approved remediation carries this audit's evidence forward in place of a new `plan` or `review-plan` run. When the
repository uses Beads, load [native Beads work](../dstack/references/native-work.md), reuse or create only the selected
bounded work, and continue with the `implement` skill when implementation is authorized. When it does not, make an
approved bounded correction directly and verify it; it does not need tracking first.
