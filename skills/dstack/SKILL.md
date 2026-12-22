---
name: dstack
description: "Shared engineering method for dstack project setup, planning, implementation, review, and audits."
---

# dstack

Beads owns tracked work and decisions; Git owns repository state; project tools own validation; the host owns agent
execution. dstack adds a repeatable engineering method, not another state system, lifecycle, documentation layout, or
task-to-commit mapping. Apply KISS, YAGNI, separation of concerns, and DRY to the workflow itself.

For tracked work, use Beads through its public `bd` CLI. Do not infer current task state by reading or editing `.beads`
storage directly. If tracked work is required and `bd` is unavailable, stop and tell the user Beads is required; do not
install or upgrade it without authorization.

## Work proportionally

Handle bounded work directly. Use a fresh context when it materially improves focused investigation, independent review,
or context isolation. When delegating, use a prepared assignment from
[references/assignments.md](references/assignments.md) instead of passing the lead conversation. The lead keeps scope
and integration responsibility, reconciles returned evidence, and does not routinely repeat a worker's investigation. No
worker panel, fixed decomposition, scheduler, or parallel code writing is required. Run a fresh context through the
host's own mechanism, such as a subagent tool or a separate session; dstack ships no launcher.

## Investigate and decide

Start from the relevant user-facing entry point, interface, or accepted task. Follow implementation, tests,
documentation, and decisions only as needed to answer a concrete uncertainty. Prefer focused discovery over bulk reads.
Return conclusions with supporting locations and unresolved uncertainty rather than acquisition history. Reuse evidence
that still describes the same state; verify disputed or load-bearing claims instead of reacquiring everything.

Current accepted intent and observed behavior outrank stale memory or historical plans. Distinguish a demonstrated
defect or reader problem from an optional preventive improvement. Stop when the requested outcome is supported well
enough to make the next decision; state uncovered areas instead of implying exhaustive coverage.

## Respect authority

Planning does not authorize implementation. Once implementation of an accepted scope is authorized, ordinary work inside
that scope does not need repeated approval. Native readiness and review findings are evidence, not authority to commit,
publish, deploy, install tools, clear blockers, or take another worker's claim. Ask when material intent or requested
actions exceed the existing authorization. Do not infer another workflow transition from the current skill's completion:
report the next recommended skill or command and stop unless the user explicitly requested it.

## Preserve useful evidence

Choose checks that answer the current question and report passing, failing, and unavailable evidence distinctly. Reuse
valid results rather than repeating checks only for ceremony. For tracked work, preserve the accepted outcome, material
discoveries, workspace/current changes, verification limits, and next action in the existing Beads record at a natural
handoff. A fresh context rechecks live Git and Beads state and continues what remains rather than replaying the previous
conversation.

Load only the references required by the selected skill or execution path. Report the delivered result or
recommendation, evidence limits, remaining work, and the next useful action.
