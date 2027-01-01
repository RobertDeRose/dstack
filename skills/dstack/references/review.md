# Review an outcome, not a procedure

Use this for implementation review and adapt the questions for optional plan review. For documentation claims and reader
journeys, consult [documentation review](documentation.md).

Start from the agreed requirements and verification evidence. Flag missing or conflicting requirements rather than
inferring intent from the implementation. For code, identify the baseline and complete intended diff, including relevant
new files. For a plan, evaluate the approach and evidence still needed without demanding implementation receipts.

## Examine requirements and design together

Could every check pass while the original user still has the problem? Trace an agreed example through the actual
interface, including likely failures and compatibility. If that rule changed tomorrow, where would it need updating?
Check for duplicated decisions, unrelated responsibilities that now have to change together and abstractions with no
current use. Explain the concrete maintenance cost. Leave unrelated cleanup alone. A correct result may need no
correction.

What state reaches this code in real use, and would the test still catch the bug with that state?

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
