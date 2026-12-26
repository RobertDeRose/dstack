---
name: dstack
description: "Shared engineering method for dstack project setup, planning, implementation, review, and audits."
---

# dstack

Use Git for repository state, the public `bd` CLI for tracked decisions and work, project checks for validation and the
host for execution. Preserve unrelated edits. Stop and explain how to resume if required Beads access is unavailable.

## Choose the depth

Handle clear, bounded, reversible work directly. Stay in the skill entry files for routine work. Open references only
for a named exception. Use ordinary behavioral regression tests, including an existing reproducer or a before/after
check. Skip deliberate fault injection, mutation runs and test-sensitivity experiments for routine changes.

Treat breaking changes, shared state, costly recovery and significant design choices as consequential. Compare a
credible alternative against the same requirements and failures. Explain the deciding tradeoff and what would reverse
it. For persisted state cover first use, interruption, concurrent edits and recovery without losing user changes for
both. When delegating use a fresh [prepared assignment](references/assignments.md).

## Investigate and verify

Try the existing path or cite evidence. Check relevant Beads decisions. Current intent and observed behavior outrank
stale memory. Search by symbol, read the matching function and tests, trace inputs to the consumer and broaden only for
a concrete question. Batch independent reads or checks in one exchange. Keep each result and exit status distinct. Reuse
current evidence across steps. Wait for dependent results and approvals before writing.

Before changing public behavior, config or stored formats, exercise existing inputs at risk, including accepted names
and abbreviations, omitted defaults or legacy data. Replay after editing. Preserve compatibility unless a break is
authorized. Test credible collisions or data loss. Across components test the production connection through its
consumer. Report unavailable baselines.

## Respect authority

Planning alone never authorizes delivery. Recheck Git, sources, decisions and task assumptions before acting on approval
or resuming. Resolve material changes first. Refresh stale ownership and readiness. Ordinary approved work needs no
repeated permission.

Commits, pushes, publishing, deployment, production access, installation, upgrades, Beads setup or repair, clearing
blockers and taking another claim require authorization. For executable examples use
[safe evidence](references/documentation.md#safe-evidence).

## Use evidence

Resolve `scripts/` from this skill. Without Python 3.9+, a helper or pipefail use native checks and inspect full JSON.
On missing, failed or uncertain Beads write results inspect `bd show ID --json` and resolve discrepancies. Never blindly
repeat a write.

For authorized verification use `scripts/check-output --quiet COMMAND [ARG ...]` or native logs. Keep the private log
path, status and failures. Inspect relevant lines for coverage, skips or uncertain results. Rerun affected and required
final checks. Report outcomes, failures, gaps and next steps. At handoff keep intent, decisions, workspace, progress,
verification and log locations in the existing Beads record.
