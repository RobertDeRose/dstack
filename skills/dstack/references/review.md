# Review an outcome, not a procedure

Use this for implementation review and adapt the questions for optional plan review. It is a method, not required report
headings. For documentation claims and reader journeys, consult [documentation review](documentation.md).

Start from the accepted outcome, unchanged behavior, actual change or proposed approach, relevant decisions, and
existing verification evidence. An implementer report is a set of claims to verify, not a verdict to endorse. For code,
identify the baseline and complete intended diff, including relevant new files. For a plan, evaluate the approach and
evidence still needed without demanding implementation receipts.

## Examine requirements and design together

Check what is missing, misunderstood, or unnecessarily added. Ask whether there is a simpler complete solution, whether
an abstraction has a current use, whether responsibilities belong in the right component, and whether duplicated
knowledge can be removed without premature generalization. These are KISS, YAGNI, separation-of-concerns, and DRY
questions—not quotas for findings. A correct result may need no correction.

Read the diff/plan first. Follow callers or surrounding code only when a changed contract, state transition, or concrete
risk requires it. Apply [behavioral testing](testing.md) to tests: identify the defect each detects rather than whether
it preserves current text or structure. Reuse valid receipts; rerun or request focused verification when changed state
or a specific evidence gap warrants it.

## Resolve findings without restarting the work

Return supported defects with locations, impact, and the smallest useful correction. Separate material defects,
questions, and optional improvements. Evaluate suggestions against the actual requirements and code; do not turn every
warning, style preference, or hypothetical future problem into required work.

After a correction, review the changed portion and affected interactions while reusing still-current evidence. A
material intent conflict returns to the user; implementation detail inside authorized scope does not. Unresolved
required defects remain visible rather than being parked and described as clean.

End with the outcome, evidence limits, and actionable recommendation. A favorable review itself never grants authority
to mutate source/task state or to commit, push, merge, publish, or deploy.
