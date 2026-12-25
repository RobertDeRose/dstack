---
name: dstack
description: "Shared engineering method for dstack project setup, planning, implementation, review, and audits."
---

# dstack

Use Git for repository state, the public `bd` CLI for tracked work and decisions, project tools for validation and the
host for execution. Stop if required Beads access is unavailable and explain how to resume. Keep the design simple.
Preserve unrelated edits.

## Work proportionally

Handle clear, local, reversible work directly. Treat breaking changes, shared state, costly recovery and significant
design choices as consequential. Open only a linked section needed now. Reuse it across steps. For delegation give a
fresh worker a [prepared assignment](references/assignments.md) and integrate its evidence.

## Investigate and decide

What still fails today? Try the existing path or cite evidence. If it suffices, show how. Otherwise address the smallest
demonstrated gap. Check relevant decisions in Beads. Current intent and behavior take precedence over stale memory.

Start at the entry point. Search for a symbol or call site, then read the matching function and its tests. Follow the
value to its consumer. Expand into surrounding code, dependencies or whole files only to resolve a specific question.
Carry forward locations, conclusions and checks. Reopen changed, disputed or missing evidence.

For consequential choices, compare a credible alternative against the same requirements and failure cases. Explain the
deciding tradeoff and what would reverse it. For stored state cover first use, interruption, concurrent edits and
recovery without losing user changes for both designs.

## Preserve compatibility

Before changing a public interface, configuration or saved format, exercise existing inputs at risk. Consider accepted
names and abbreviations, omitted defaults, legacy requests and saved data. Replay through the same interface after
editing. Test a credible collision or data loss. Preserve behavior unless a break is authorized. Report missing
baselines.

## Respect authority

Stop at the authorized outcome. Planning alone never authorizes delivery. Before writing after approval or resuming,
compare live Git state, sources, decisions and tracked work with the accepted assumptions. Resolve material changes
first. Refresh uncertain ownership or readiness. Ordinary approved work needs no repeated permission.

Commands, reviews and readiness grant no authority. Commits, pushes, publication, deployment, production access, tool
installation or upgrades, Beads setup or repair, clearing blockers and taking another claim require user authorization.
For executable examples read [safe evidence](references/documentation.md#safe-evidence) first.

## Preserve useful evidence

Resolve `scripts/` from this skill and run from the target repository. Without Python 3.9+ or a helper, use native
tools. Investigate errors before proceeding.

For noisy builds and test suites use `scripts/check-output COMMAND [ARG ...]` on an authorized command, or capture a log
natively. Read the status and excerpt first. Inspect missing details by line number. Keep command, result and log
location together. Reuse passing checks while inputs and environment match. Rerun affected checks and any required final
suite.

Report the outcome, passes, failures, gaps and next safe action. At handoff preserve intent, decisions, workspace,
progress and verification evidence in the existing Beads record.
