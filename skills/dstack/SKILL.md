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

Match the depth of investigation, planning and reporting to the risk. Use established defaults for routine choices.
Beyond required approvals, ask only when the answer changes the outcome, risk or authorized scope. Explain unfamiliar
terms on first use and give the reason for consequential choices.

Handle bounded work directly. Use a fresh context when it materially improves focused investigation, independent review,
or context isolation, and run it through the host's own mechanism, such as a subagent tool or a separate session. When
delegating, write a [prepared assignment](references/assignments.md) instead of passing the lead conversation. The lead
keeps scope and integration responsibility, reconciles returned evidence, and does not routinely repeat a worker's
investigation.

## Investigate and decide

Start from the relevant user-facing entry point, interface, or accepted task. Follow implementation, tests,
documentation, and decisions only as needed to answer a concrete uncertainty. In a repository that uses Beads, earlier
decisions can be in issues or in memories, which `bd memories <term>` searches. Prefer focused discovery over bulk
reads. Return conclusions with supporting locations and unresolved uncertainty rather than acquisition history. Reuse
evidence that still describes the same state; verify disputed or load-bearing claims instead of reacquiring everything.

Current accepted intent and observed behavior outrank stale memory or historical plans. Distinguish a demonstrated
defect or reader problem from an optional preventive improvement. Stop when the evidence supports the next decision.

Separate the problem from the suggested solution. Check whether existing behavior or a smaller change can meet the need.
Weigh ongoing maintenance and compatibility before adding dependencies or abstractions. When evidence favors a different
approach, recommend it and explain the tradeoff. Respect explicit constraints and resolve any change of scope with the
user.

## Respect authority

The user authorizes each kind of action. Planning does not authorize implementation, and finishing one skill does not
start the next: report the recommended next skill or command and stop unless the user already asked for it. Once
implementation of an accepted scope is authorized, ordinary work inside that scope needs no repeated approval.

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

Report passing, failing and unavailable checks distinctly. At a natural handoff keep the problem, accepted outcome,
significant decisions, workspace and progress, verification evidence and limits, and next action in the existing Beads
record for tracked work. Continue from that evidence without replaying the conversation.

Load only the references required by the selected skill or execution path. Report the delivered result or
recommendation, evidence limits and remaining work. When blocked, identify what is safe to keep, the smallest action
that would unblock progress and how to resume.
