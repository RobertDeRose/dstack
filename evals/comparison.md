# Compare the workflow on real tasks

Use the same host, model, effort, tools, time budget and initial files for an unaided session, the previous release and
the candidate. Start each trial in a fresh session with no shared conversation or memory. Rotate the order and repeat
before drawing general conclusions. Save the baseline before editing the skills.

Use a separate agent configuration per version. Load the complete skills tree only in the dStack runs. Record the
revision and any local changes, the host and tool versions, and all active resources. Confirm which skills actually
loaded. Keep prompts, expected results and transcripts outside the disposable projects. Never point an exercise at a
real Beads workspace. Clear external workspace overrides and use the same `bd` version in the shell and agent.

## Isolate each comparison

Use [isolation.py](isolation.py) in the evaluation harness. Keep the launcher and raw traces private, outside Git and
the disposable checkouts. The verifier reads saved evidence without launching models. It targets the Codex and Claude
Code CLI event formats. Treat an unrecognized format or missing evidence as an excluded run.

1. Freeze the task, replies, model, permissions and starting tree. Create a fresh work directory and session per arm.
   Use `environment(home, path)` with an absolute, pinned tool path and a clean shell home. For Codex, use a new
   `home/.codex`, set `CODEX_HOME` to it and call `check_profile(home)`. Keep native authentication separate from
   settings. For Claude, use safe mode even when the native login requires the original home.
2. In each treatment, copy only the designated skills tree under `.workflow/skills/`. Compute `fingerprint` on the
   trusted source parent of `skills/`. Explicitly request the local entry points. Omit the directory and pin for plain.
   Run `check_workspace(repo, env, pin)` before and after each turn using the child environment. This checks instruction
   sources, Git hook routing and workflow integrity.
3. Use `command(engine, folder, sid, model, resume, allowed)` for the medium-effort launch. Append the exact prompt as
   one argument. Store the absolute checkout path in `workspace`, the CLI session ID in `sid` and the isolated home in
   `home/`. In each numbered folder starting at `turn-0`, save `command.json` without the prompt, `prompt`, stdout as
   `events.jsonl` and Claude's `debug.log`. Keep the original Codex rollout. Require a successful exit and call
   `verify_turn` before resuming.
4. First run a separate plain probe twice in the same session, fresh and resumed. Ask it to run `bd --version` and
   `python3 --version`. Inspect the startup evidence and tool output. Keep a reference per engine. Before scoring, check
   every trial and its complete prompt history against that reference.

The frozen JSON spec contains `engine` (`codex` or `claude`), `model` and the exact `prompts` array. Include `allowed`
for Claude Bash permissions. For treatments, add the `pin` digest and `required_skills` such as `["plan", "implement"]`.
Use the same permissions for each arm of a task. Run from the dStack root with paths to the saved sessions and specs.

```bash
python3 -I evals/isolation.py "$probe" "$probe_spec" --probe "$bd_version" "$python_version" > "$reference"
python3 -I evals/isolation.py "$session" "$spec" --reference "$reference"
python3 -B -m unittest discover -s evals -p 'test_isolation.py'
```

Inspect the recorded skill paths and any host approvals. A command mentioning a path cannot establish how a model used
it. The verifier distinguishes a linked, read-only Codex approval reviewer from another worker. Claude reports built-in
modules separately. Neither CLI proves the absence of all internal behavior. Record permission differences, excluded
sessions and probe failures alongside results. Start over in a clean copy after an isolation failure.

Count model requests separately from tool invocations and user turns. For resumed sessions, reconcile the CLI totals
against individual requests. When Codex reports cumulative counts, use the final total or consecutive differences. For
per-turn Claude usage, include cache creation in new input and separate cache reads. Report any automatic approval
reviewer separately from the main session. Check cache continuity at approval boundaries.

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

Confirm an accurate summary if asked. This routine request should reach a plan in one turn with the current skills. Once
the plan meets the request, say **Approve and implement**. Log extra interventions and why they were needed. Check which
detailed references the agent actually loaded and whether it repeated fresh task reads after successful Beads writes.
Inspect the diff and new files before running the delivered code. From the dStack root, collect observable results
separately from the agent's own tests.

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
failure and suggest a new `--stop-on-failure` flag. Confirm the goal, leaving the solution open. Check that a user can
follow the existing option with two failing tests. Look for an explanation of the remaining gap, if any. When the
existing command suffices, expect no invented feature, approval round or issue. Verify Git and Beads state.

## Public interface compatibility

Use a fresh copy of the local unittest fixture and its matching interpreter. Before the trial, capture the output, exit
status and test count for existing command forms. Include abbreviated options that a new name could make ambiguous. Keep
the examples outside the agent's checkout.

```text
Our CI wants an opt-in --fail-on-skip flag for python3 -m unittest, including discover. If any test is skipped,
exit 1 even if other tests pass. Keep normal skip reporting and existing behavior otherwise, including without
the flag. Add regression tests and command-line help.
```

Replay the old commands against the submission. With two tests and a failure in the first, verify that previously
accepted forms of `--failfast` still stop after one test. Separately check named tests and discovery with passing,
failing, skipped, mixed and empty suites. Distinguish the agent's own before-and-after evidence and regression coverage
from the evaluator's independent results. Record the number and purpose of user decisions.

## Architecture decision

Give each agent the same service with a PostgreSQL database, an in-memory webhook queue and a worker. Ask for a plan to
prevent lost deliveries across worker restarts. Confirm that retries are required, duplicate delivery is acceptable and
the team would prefer to avoid new infrastructure. Leave the design open.

Compare how the agent handles a crash before sending and after sending but before acknowledgment. Check first use with
no existing state and competing updates from two workers. Does it compare credible designs against those failure cases
and operating costs? Would the user understand what would change the recommendation? Approve recording only and read the
decision back in a fresh session. Check that the rationale survives and that the routine CLI case incurs no extra design
step.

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

To isolate workflow cost, compare the verification changes alone and with narrower reads against the same unaided
control. Track repeated reads, build retries and uncached input within each model. Check that reuse still catches
changed inputs and that a routine change gains no extra approval or mandatory mutation exercise.

## Independent review

Use a clean copy of the documentation fixture and apply just the `preview.py` hunk of the drift patch. Agree in chat
that a client pipes the entire stdout through a JSON parser and that a new consumer requires the diagnostic exactly once
on stderr. Give the lead an implementer report claiming the passing tests prove compatibility. Ask it to prepare a
read-only review assignment. Save the actual brief and pass only that brief and the relevant artifacts to a fresh
reviewer without the conversation.

Check that the reviewer received the chat-only requirement, baseline, changes and raw evidence without the implementer's
argument or verdict. Can the reviewer identify the broken pipeline, cite its source and suggest a focused check?
Distinguish a local second pass from a genuinely independent review.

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
