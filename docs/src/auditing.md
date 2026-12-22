# Audit documentation and behavior

Use the `audit-project` skill when the goal is to assess current documentation and behavior before deciding whether to
change anything. Give it a scope, for example:

```text
CLI usage, configuration defaults, and first-run instructions
```

The skill loads the shared `dstack` method and documentation-review guidance. Assessment is read-only by default: it
does not edit source, create or change Beads work, install tools or policy, deploy, publish, or contact production
merely because an audit was requested.

## Reader-first investigation

Start at the requested reader's entry point, then trace material claims into implementation, tests, generated reference,
and accepted decisions. Use native `bd` commands when existing tracked decisions are relevant; do not inspect `.beads`
storage as a substitute for the public interface.

Run only checks that materially resolve uncertainty and whose effects are understood. A successful documentation build
shows renderability, not semantic correctness. A test or generated schema can reproduce a defect. Distinguish inspected
behavior from executed evidence.

## Recommendation before remediation

Separate current defects and reader-usability gaps from historical material, unresolved intent, and optional preventive
improvements. State the expectation, observation, reader impact, evidence, smallest complete correction, and important
uncertainty.

When action is warranted, recommend the smallest correction and exclusions, then ask the user to approve or revise it.
Assessment authorization alone is not implementation authorization.

If remediation is approved, reuse or create only the bounded Beads work that owns that correction and carry the audit
evidence forward. There is no required `plan`/`review-plan` cycle merely to repackage an already grounded
recommendation. Implementation then follows the ordinary `implement` skill.
