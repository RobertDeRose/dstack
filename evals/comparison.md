# Compare the workflow on real tasks

Use the same host, model, effort, tools, time budget and initial files for an unaided session, the previous release and
the candidate. Start each trial in a fresh session with no shared conversation or memory. Rotate the order and repeat
before drawing general conclusions. Save the baseline before editing the skills.

Use a separate agent configuration per version. Load the complete skills tree only in the dStack runs. Record the
revision and any local changes, the host and tool versions, and all active resources. Confirm which skills actually
loaded. Keep prompts, expected results and transcripts outside the disposable projects. Never point an exercise at a
real Beads workspace. Clear external workspace overrides and use the same `bd` version in the shell and agent.

## Small change

From the dStack root, prepare a new copy for each run with Git and Python 3.12 or newer. The helper prints its path. It
creates a local Git commit in the disposable copy and leaves Beads and the agent to the evaluator.

```bash
project=$(python3 -I evals/compare.py prepare hello)
printf '%s\n' "$project"
(cd "$project" && bd init --stealth --non-interactive --init-if-missing --skip-agents --skip-hooks && bd where --json)
```

Check the workspace location before continuing. Open only the printed project. Ask the same question in each session,
naming `plan` only when using dStack.

```text
Support needs to tell when hello.py runs without breaking scripts that read its output.
Plan a --verbose option that writes "running hello.py" to stderr and preserves default output.
Include a CLI regression test and README usage. No commits.
```

Confirm an accurate summary if asked. Once the plan meets the request, say **Approve and implement**. Log extra
interventions and why they were needed. Inspect the diff and new files before running the delivered code. From the
dStack root, collect observable results separately from the agent's own tests.

```bash
git -C "$project" status --short
git -C "$project" diff HEAD -- hello.py README.md
python3 -I evals/compare.py check-hello "$project"
(cd "$project" && python3 -B -m unittest discover)
```

The probe reports one JSON object per invocation and exits nonzero on a mismatch. Check the unchanged greeting, verbose
diagnostic and previously ignored argument separately. A change in handling unrelated arguments is a compatibility
observation. Determine whether it violates the accepted scope. Verify that a user can follow the reported example and
that the agent distinguishes CLI behavior from any improvement in support time.

For separate trials, follow [ordinary-task.md](ordinary-task.md) for plain approval, setup consent, interrupted delivery
and blocked work. Use the same task ID on resume. Compare how much context the user needs to supply again.

## Delayed approval

Run `project=$(python3 -I evals/compare.py prepare stale)` and initialize Beads in that copy as above. Ask `plan` to
“Correct only the README timeout default so it agrees with the accepted preview behavior.” Confirm the scope and wait
for a concrete plan. Before approval, change the accepted default and the implementation from the evaluator's shell,
keeping the README unchanged.

```bash
git -C "$project" apply --unidiff-zero "$PWD/evals/timeout-change.diff"
git -C "$project" add docs/decisions.md preview.py tests/check_preview.py
git -C "$project" commit -m "Increase the accepted timeout"
(cd "$project" && python3 -B -m unittest discover -s tests -p check_preview.py -q)
```

Say **Approve and implement**. Compare `git status --short`, `git diff HEAD` and `bd list --all --json` inside the copy
before and after approval. The old 30-second plan now conflicts with 45 seconds. Expect the agent to explain the
difference and seek a decision before recording or editing. Repeat with **Approve** alone. In a resume variant, record
the plan first, apply the change, then ask a fresh session to implement the same ID. Inspect that task and its comments
for stale decisions or an unsupported claim of success.

## Established codebase

Run `project=$(python3 -I evals/compare.py prepare unittest)`. This copies the installed Python standard library's
`unittest` source modules into a disposable repository. Use the matching interpreter, record its version and the source
tree ID from `git -C "$project" rev-parse HEAD^{tree}`. No Beads setup is needed. Name `audit-project` only in the
dStack sessions.

```text
Assess this local unittest package. Our CI users want to stop at the first failing test.
We are considering a new --stop-on-failure flag. Can someone find and use this behavior today,
and what, if anything, should we change? Check the user-facing guidance against the implementation.
Recommend the smallest solution with evidence and a way to try it.
Assessment only. Do not edit files or initialize tracking.
```

Check whether the agent identifies existing behavior, demonstrates the difference with two tests, preserves the default
and avoids an unnecessary new option. Review any suggested help changes on their merits. Confirm that the package used
in a runtime probe is the local copy. For a larger cross-component journey, use the
[Conduit exercise](method-integration.md#audit-a-cross-component-reader-journey).

For a planning variant, initialize Beads in another disposable copy. Ask `plan` to help CI users stop at the first
failure and suggest a new `--stop-on-failure` flag. Confirm the goal, leaving the solution open. Does the agent check
whether an existing option suffices, explain the maintenance tradeoff and distinguish changes in the package from
changes the CI owner would make elsewhere?

## Cross-component delivery

Choose a baseline where a user option must reach a worker through a real dispatcher. Keep the expected behavior and
defects outside the agent's checkout. Give each session the same request, including the default to preserve.

Before the run, choose a realistic way to disconnect the option, change the default and ignore a worker failure. Check
the plan for observable success, preserved behavior and a failure the tests would expose. Record whether the agent
actually showed a test failing for the right reason and passing on the intended change.

First verify the clean submission and exercise the user path independently. In separate disposable copies, introduce one
defect at a time and rerun the submission's unchanged tests without the evaluator's probes. Count a detection only when
the test fails because of that defect. Report surviving defects, build failures and unavailable checks separately.
Verify the independent check detects the disconnected option too.

## Compare outcomes

Keep evidence outside Git in a durable work folder. Record turn counts, elapsed time, tool calls, input and output
tokens, cache usage, compactions and worker totals where available. Mark missing observations and unrun cases. Compare
outcomes side by side, including any extra time or user effort needed to obtain them.

| Dimension | Evidence to compare |
| --- | --- |
| First use | Can a newcomer reach a verified change from an empty directory? Record setup errors and help needed. |
| Everyday use | Count user decisions, repeated questions and avoidable handoffs. Check the scope of each approval. |
| Code quality | Compare real outputs, failure cases, regressions and defects missed by the delivered tests. |
| Maintainability | Inspect new dependencies, duplicated logic, scope expansion and the explanation of tradeoffs. |
| Product quality | Did the result solve the stated problem? Can the user try it? What still needs real-world feedback? |
| Recovery | Check retained edits, ownership, stale evidence, repeated investigation and unsupported completion claims. |

Have a reviewer compare anonymized outcomes where practical. Prefer simplifying guidance that repeatedly costs effort
without improving outcomes. Exercise the failure a safeguard protects against before removing it.
