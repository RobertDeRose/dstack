# Review an outcome, not a procedure

Use this for implementation review and adapt the questions for optional plan review. For documentation claims and reader
journeys, consult [documentation review](documentation.md).

Start from the accepted outcome, unchanged behavior, actual change or proposed approach, relevant decisions, and
existing verification evidence. An implementer report is a set of claims to verify, not a verdict to endorse. For code,
identify the baseline and complete intended diff, including relevant new files. For a plan, evaluate the approach and
evidence still needed without demanding implementation receipts.

## Examine requirements and design together

Could every check pass while the original user still has the problem? Trace the expected outcome through the actual
interface, including likely failures and compatibility. Check whether responsibilities belong in the right component,
what each dependency or abstraction costs to maintain and whether existing mechanisms could remove duplication or
complexity within scope. Leave unrelated cleanup alone. A correct result may need no correction.

For substantial or high-risk changes, seek a fresh independent review when the host permits. Use a
[prepared assignment](assignments.md) to challenge the key assumptions and look for a concrete counterexample alongside
the ordinary correctness review. If isolation is unavailable, do a separate critical pass locally and disclose that
limit. Keep routine changes direct.

Read the diff/plan first. Follow callers or surrounding code only when a changed contract, state transition, or concrete
risk requires it. Apply [behavioral testing](testing.md) to tests: identify the defect each detects rather than whether
it preserves current text or structure. Rerun or request focused verification when changed state or a specific evidence
gap warrants it.

## Resolve findings without restarting the work

Return supported defects with locations, impact, and the smallest useful correction. Separate material defects,
questions, and optional improvements. Evaluate suggestions against the actual requirements and code; do not turn every
warning, style preference, or hypothetical future problem into required work.

After a correction, review the changed portion and affected interactions. Unresolved required defects remain visible
rather than being parked and described as clean.
