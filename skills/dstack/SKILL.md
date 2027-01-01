---
name: dstack
description: "Shared engineering method for dstack project setup, planning, implementation, review, and audits."
---

# dstack

Use Git for repository state, the public `bd` CLI for tracked decisions and work, project checks for validation and the
host for execution. Preserve unrelated edits. Stop and explain how to resume if required Beads access is unavailable.

Use behavior-driven development. Agree on an example of the user's situation, action and observable result. Include what
must stay true and what must never happen. Use the same examples for acceptance, tests, documentation and review.

Choose the simplest design that satisfies those examples. Give each rule one home, reuse existing behavior and separate
responsibilities that change independently. Avoid abstractions for hypothetical needs. Similar code alone doesn't
justify coupling independent rules.

## Choose the depth

Judge the effect of a wrong result in use. Work is consequential if it changes or judges shared or persistent state,
defines how components interact, breaks compatibility, makes recovery costly or requires a significant design choice.
Compare a credible alternative against the same requirements and failures. Explain the deciding tradeoff and what would
reverse it. For persisted state cover first use, interruption, concurrent edits and recovery without losing user changes
for both. When delegating use a fresh [prepared assignment](references/assignments.md).

Routine work has a clear, local, reversible effect with low risk and none of those decisions. Stay in the skill entry
files unless a named exception applies. Use ordinary behavioral regression tests, including an existing reproducer or a
before/after check. Skip deliberate fault injection, mutation runs and test-sensitivity experiments.

## Investigate and verify

Try the existing path or cite evidence. Check relevant Beads decisions. Current intent and observed behavior outrank
stale memory. By default, search source by symbol. Read the matching function and tests, trace inputs to the consumer
and broaden only for a concrete question. Batch independent reads or checks in one exchange. Keep each result and exit
status distinct. Reuse current evidence across steps. Wait for dependent results and approvals before writing.

Use CodeGraph only when the user or project instructions request it. Query an existing index with the CLI (e.g.
`codegraph callers <symbol>`) and verify results in current source. If unavailable, stale or inconclusive, search
directly without installing or reindexing.

Before changing public behavior, config or stored formats, exercise existing inputs at risk, including accepted names
and abbreviations, omitted defaults or legacy data. Replay after editing. Preserve compatibility unless a break is
authorized. Test credible collisions or data loss. Across components test the production connection through its
consumer. Report unavailable baselines.

For consequential state changes or checks, challenge the proposed design with one counterexample. What could make its
evidence look valid while its answer is wrong? A name can refer to a different object. Shared data can remain valid for
one consumer and expire for another. Trace every way the old result could reach the consumer, including through newly
computed inputs. Identify the observation that distinguishes the two outcomes.

## Respect authority

Planning alone never authorizes delivery. Honor explicit requests to deliver routine work without asking twice. After a
pause recheck Git, sources, decisions and task assumptions. Resolve material changes first. Refresh stale ownership and
readiness. Preserve requested checkpoints and consequential plan approval.

Commits, pushes, publishing, deployment, production access, installation, upgrades, Beads setup or repair, clearing
blockers and taking another claim require authorization. For executable examples use
[safe evidence](references/documentation.md#safe-evidence).

For plan edits and closure, use `--if-revision="$revision"` with the exact revision from the issue you reviewed. Review
comments and blockers separately. They can change without a revision change. On conflict, reread and reconcile before
deciding whether to proceed. Never retry unguarded. For older Beads see [native work](references/native-work.md).

## Use evidence

Resolve `scripts/` from this skill. Without Python 3.9+, a helper or pipefail use native checks and inspect full JSON.
On missing, failed or uncertain Beads write results inspect `bd show ID --json` and resolve discrepancies. Never blindly
repeat a write.

For authorized verification use `scripts/check-output --quiet COMMAND [ARG ...]` or native logs. Keep the private log
path, status and failures. Inspect relevant lines for coverage, skips or uncertain results. Rerun affected and required
final checks. Report outcomes, failures, gaps and next steps. At handoff keep intent, decisions, workspace, progress,
verification and log locations in the existing Beads record.
