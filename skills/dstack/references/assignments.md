# Prepared assignments

Start a fresh worker without the lead conversation. Supply the relevant instructions and evidence explicitly. Write the
brief as ordinary prose sized to the work, and leave out what does not apply.

Every brief gives the worker:

- the goal: the question to answer or the accepted outcome to deliver, and any neighboring work whose boundary it should
  respect rather than repeat;
- the state to work from: workspace, branch or revision, baseline, and relevant pending changes;
- where to start: entry points, evidence, and decision excerpts with their locations;
- the rules that apply: repository instructions, accepted constraints, and what the worker may change;
- what to return: the conclusion or delivered change, supporting locations, checks actually run with their results,
  remaining uncertainty, and the next action, without the search transcript.

Implementation and review briefs also carry [behavioral testing](testing.md), and review briefs carry
[review guidance](review.md), each as a location the worker can read or as the relevant excerpt.

The lead keeps scope, the Beads claim, integration, completion, and any authorized commit. Workers leave Beads, branches
and history, and external systems alone, and dispatch no further workers.

## Research

Research is read-only. Ask the worker to distinguish discrepancies from possible improvements.

## Implementation

Name the existing task ID, the behavior and other edits to preserve, the edit scope, the current documentation the
change affects, and how to verify the result through observable behavior and project-owned commands. One worker writes
code at a time. Ask it to report a material ambiguity rather than resolve it alone.

## Review

Give a fresh reviewer a neutral brief with only these three parts.

- **Agreed requirements.** State the user need, acceptance criteria, constraints, behavior to preserve and binding
  decisions. Include requirements settled only in conversation.
- **Evidence.** Supply the baseline, complete change including new files and locations of raw checks. For plan review,
  supply the proposal and evidence still needed instead of a diff.
- **Assignment.** Request supported findings with locations, evidence gaps and a recommended action. Include applicable
  instructions and permissions. Review is read-only and runtime checks require separate authority.

Before sending, remove anything known only from the implementer's report, including paraphrases and warnings about its
claims. Extract requirements from mixed records. Keep the implementer's reasoning and verdict with the lead until the
independent assessment is complete, then reconcile the two.
