# Prepared assignments

A fresh worker knows only what its brief says: it does not inherit the lead conversation, the loaded skills, or the
repository instructions. Write the brief as ordinary prose sized to the work, and leave out what does not apply.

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

Give the accepted outcome, the diff snapshot and baseline including new files, and the implementer's claims with the
locations of their verification receipts. The reviewer verifies those claims against the change, not the report. Review
is read-only, and runtime checks need separate authority. Ask for supported findings with locations, evidence gaps, and
a recommended action.

For plan review, give the proposed approach and the evidence still needed in place of a diff.
