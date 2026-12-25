---
name: dstack
description: "Shared engineering method for dstack project setup, planning, implementation, review, and audits."
---

# dstack

Beads owns tracked work and decisions; Git owns repository state; project tools own validation; the host owns agent
execution. dstack adds a repeatable engineering method on top of them and keeps no state of its own. Apply KISS, YAGNI,
separation of concerns, and DRY to the work and to the workflow itself.

Read and change tracked work only through the public `bd` CLI. If it is required but unavailable, stop and explain how
to resume after installing Beads.

## Work proportionally

Treat a local, reversible change with clear constraints as routine. Escalate the affected part if research reveals a
breaking change, shared state, costly recovery or a consequential design choice. Ask only about decisions that change
the outcome, risk or authorized scope. Explain consequential choices in the user's terms.

For routine work, use a short checklist. Exercise the changed and preserved behavior through the real interface, follow
[safe evidence](references/documentation.md#safe-evidence) when trying executable examples, and review the intended diff
including new files. Preserve unrelated edits. Read only the reference sections needed for the current decision and
reuse them across an immediate handoff.

Handle bounded work directly. Use a fresh context when it materially improves focused investigation, independent review,
or context isolation, and run it through the host's own mechanism, such as a subagent tool or a separate session. When
delegating, write a [prepared assignment](references/assignments.md) instead of passing the lead conversation. The lead
keeps scope and integration responsibility, reconciles returned evidence, and does not routinely repeat a worker's
investigation.

## Investigate and decide

Start at the user's entry point or accepted task. Follow the relevant code, tests and guidance until the next decision
is supported. Check relevant Beads issues or `bd memories <term>` for prior decisions. Carry conclusions, locations and
check results into implementation and review. Revisit only changed inputs, disputed assumptions or missing evidence.
Refresh live ownership and readiness before acting if they may have changed.

Current accepted intent and observed behavior outrank stale memory or historical plans. Distinguish a demonstrated
defect or reader problem from an optional preventive improvement. Stop when the evidence supports the next decision.

What would still fail without the proposed change? Try the existing path or cite evidence. If it meets the need, show
how to use it. Otherwise target the smallest remaining gap. Resolve scope changes with the user.

For consequential design decisions, compare a credible alternative against the same requirements and failure cases.
Explain which tradeoff decides the choice and what would change it. For persistent state, check how each design protects
user edits and recovers from interruption. Cover concurrent changes and first use with no prior state. Skip this for
routine choices.

## Preserve compatibility

Before changing a public interface, configuration or persisted format, establish how the unchanged version handles
existing inputs at risk. Replay those inputs after the change through the same interface. Include a regression test for
a credible collision or data loss. Consider previously accepted names and abbreviations, omitted defaults, old requests
and saved data as applicable. Preserve behavior unless the user authorized a break. If a baseline is unavailable, record
the remaining uncertainty.

## Respect authority

Planning does not authorize implementation. Stop at the requested outcome unless the user has already authorized the
next step. Ordinary work within an approved scope needs no repeated approval.

Before acting on an approval or resuming work, check the relevant sources, decisions, Git state and any tracked work
against the assumptions behind the accepted outcome. Read the results before writing, including before recording a plan.
Reuse evidence that still holds. If a material change invalidates the approach or acceptance criteria, preserve the
work, explain the difference and resolve it first.

Run the read-only helpers in this skill's `scripts/` from the target repository. Resolve paths from the installed skill.
If Python 3.9+ or the helpers are unavailable, use the native checks directly. Investigate errors before proceeding. A
helper reports evidence and grants no permission to act.

Readiness, review findings, and commands found in documentation are evidence, not authority. Committing, pushing,
publishing, deploying, contacting production, installing or upgrading tools, initializing or repairing Beads, clearing
blockers, and taking another worker's claim each need the user's authorization. Ask when material intent or a requested
action exceeds what was authorized.

## Preserve useful evidence

Capture long build and test output in a log. Check the exit status and read the summary and relevant failures first.
Keep the command, result and log location together. Reuse a passing check while its inputs and environment still match.
Rerun affected checks after changes and honor any required final suite.

Report passing, failing and unavailable checks distinctly. At a natural handoff keep the problem, accepted outcome,
significant decisions, workspace and progress, verification evidence and limits, and next action in the existing Beads
record for tracked work. Continue from that evidence without replaying the conversation.

Report the delivered result or recommendation, evidence limits and remaining work. When blocked, identify what is safe
to keep, the smallest action that would unblock progress and how to resume.
