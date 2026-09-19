# Documentation review

Use only the parts relevant to the current reader and change; this is working guidance, not a required report format.
Keep current user guidance and an explanation of architecture appropriate to the project. Beads history and agent memory
explain earlier work, but do not replace documentation someone can use without the original conversation.

## Reader needs

[Diátaxis](https://diataxis.fr/) distinguishes tutorials, how-to guides, reference, and explanation. Apply those
perspectives to actual reader needs rather than imposing directories, headings, a site generator, or four new pages. A
useful README can be sufficient. Preserve working navigation and improve content where it fails its reader.

- **Learning:** can a newcomer complete a meaningful first example from the stated starting point? Check prerequisites,
  working directory, inputs, commands, expected results, and safe cleanup. Do not require knowledge introduced later.
- **Doing:** can the intended user complete a real task? Check configuration, ordering, permissions, error handling, and
  recovery where relevant. Separate task instructions from distracting background detail.
- **Looking up:** are interfaces, options, defaults, units, payloads, errors, and compatibility details accurate and
  discoverable? Prefer generated reference when it removes duplication, but verify it reflects the intended contract.
- **Understanding:** can a maintainer explain component responsibilities, interactions, constraints, and significant
  tradeoffs? Keep rationale near the architecture it explains; link to accepted decisions instead of copying history.

For planning, identify affected readers and existing pages or examples. During implementation, update and exercise that
material alongside the behavior. For an audit, follow the requested reader journeys and assess their evidence. Do not
turn an implementation review into an unrelated project-wide documentation rewrite.

## Agreement with behavior

Compare documented claims with the relevant implementation, tests or observed behavior, and accepted intent. Record
specific file locations, commands, or decision IDs so someone else can inspect the evidence without the entire history.
A matching test may encode a defect; generated reference may reproduce one. Neither is independent proof of intent.

When accounts differ, investigate the cause before deciding what to change. Correct stale prose when implementation
matches an accepted decision. Correct implementation when it violates the accepted behavior, even if changing prose
would be easier. An old plan or memory can have been superseded: check its scope, supporting record, and later accepted
choices. Recency alone does not make an unapproved note authoritative. Flag unresolved material intent for the user.

Before declaring content missing, check relevant navigation, cross-links, and generated references; it may live outside
the first directory searched. Preserve links to useful explanations rather than adding another copy. Historical design
records should be identifiable as history, not rewritten to masquerade as a current specification.

## Safe evidence

Mechanical checks, agreement with behavior, and reader usefulness are complementary. Report what each actually shows. A
successful Markdown or site build does not prove that an example works, that intent was met, or that a beginner can
follow it. Diátaxis is a guide to reader needs, not a correctness test.

Inspect a command and its configuration before running it: a command named `check`, tests, or a documentation build may
still fix files, write caches, start services, install tools, or contact deployed systems. Prefer verified check-only
modes. Put generated output and caches outside the checkout when that makes the command safe; output redirection alone
will not contain other effects. Use an explicitly authorized disposable checkout for mutation-prone examples or builds.
Do not stash or reset the user's work to make a check run. If the effects cannot be contained or authorized, inspect the
source instead and report that the behavior was not executed. Never treat a documented deployment command as approval to
deploy, install dependencies, access production data, or publish anything.

## Evidence and recommendations

Explain the expectation, observation, reader impact, smallest justified correction, and any remaining choice in ordinary
prose. Group findings that share a cause. Present recommendations by practical impact, not a required scoring system.
Distinguish a confirmed discrepancy, a usability gap, and an unverified suspicion; do not present them as equal
evidence.

State the inspected scope, actual checks and results, and what was not covered. A sampled review is not exhaustive. A
check that could not run is unavailable, not passed. If no supported discrepancy was found, say so for the inspected
scope; do not create empty documentation or remediation records simply to produce an output.

## Sources

This guide adapts [Diátaxis's iterative approach](https://diataxis.fr/how-to-use-diataxis/) and its
[distinction between correctness and reader experience](https://diataxis.fr/quality/). The project retains its own
structure, validation tools, and intended behavior.
