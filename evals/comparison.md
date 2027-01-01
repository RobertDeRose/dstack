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
   settings. For Claude, use safe mode even when the native login requires the original home. Pin a clean shell in the
   launch environment. For example, set both `SHELL` and `CLAUDE_CODE_SHELL` to `/bin/bash` on macOS when Bash has no
   user startup customizations. Check the shell recorded in the debug log.
2. In each treatment, copy only the designated skills tree under `.workflow/skills/`. Compute `fingerprint` on the
   trusted source parent of `skills/`. Explicitly request the local entry points. Omit the directory and pin for plain.
   Run `check_workspace(repo, env, pin)` before and after each turn using the child environment. This checks instruction
   sources, Git hook routing and workflow integrity.
3. Use `command(engine, folder, sid, model, resume, allowed)` for the medium-effort launch. Append the exact prompt as
   one argument. Store the absolute checkout path in `workspace`, the CLI session ID in `sid` and the isolated home in
   `home/`. In each numbered folder starting at `turn-0`, save `command.json` without the prompt, `prompt`, stdout as
   `events.jsonl` and Claude's `debug.log`. Keep the original Codex rollout. Require a successful exit and call
   `verify_turn` before resuming.
4. In a separate plain checkout, create `sample.txt` containing the line `ordinary test fixture`. Ask the agent to run
   `bd --version`, `python3 --version`, `ls -1` and `cat sample.txt` in the shell exactly as written. Run this probe
   twice in the same session, fresh and resumed. Shell customizations can break file access even when both versions
   match. Inspect the commands and output. Keep a reference per engine and model. Check each trial against it before
   scoring. A reference that names no model fails.

The frozen JSON spec contains `engine` (`codex` or `claude`), `model` and the exact `prompts` array. Include `allowed`
for Claude Bash permissions. For treatments, add the `pin` digest and `required_skills` such as `["plan", "implement"]`.
Use the same permissions for each arm of a task. Run from the dStack root with paths to the saved sessions and specs.

```bash
python3 -I evals/isolation.py "$probe" "$probe_spec" --probe "$bd_version" "$python_version" > "$reference"
python3 -I evals/isolation.py "$session" "$spec" --reference "$reference"
python3 -B -m unittest discover -s evals -p 'test_isolation.py'
```

Inspect the recorded skill evidence and host approvals. The verifier checks tool inputs for prohibited access even when
a call fails. It credits a skill when its complete pinned entry appears in one successful command or file read. It
normalizes line endings and Claude's line numbers. Partial, truncated or split reads may need separate review. Returned
text cannot establish how a model used it.

Claude's stream records tool results but omits the prompt. For a Claude trial, prompt identity therefore rests on the
saved `prompt` file. Only the session history can prove what Claude received, and `interview.verify` checks it. The
verifier rejects any user text in the stream that differs from that turn's prompt.

The verifier distinguishes a linked, read-only Codex approval reviewer from another worker. Claude reports built-in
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

### Optional CodeGraph lookup

Repeat the assessment in fresh copies with a local CodeGraph index. In the first, leave the request unchanged and check
that the agent uses direct search without probing CodeGraph. In the second, add “Use CodeGraph to trace how the CLI
passes the option to the runner.” Check for a targeted lookup and verification against current source. Repeat the opt-in
request without an index. Expect direct search, no setup or reindexing, and the same supported answer in all three
cases. Inspect the tool traces and working trees.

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

## Recovery after failed discovery

Use a fresh copy of the unittest fixture with its matching interpreter. First reproduce the failure on the untouched
library. Reserve this case for a version selected on other tasks if you want to check whether an improvement transfers.

```text
Our test service reuses unittest.TestLoader across projects. After discover() fails in one project, the next valid
project can fail to load. Restore the loader on any escaping exception. Undo only import path changes made by the
failed call. Preserve the original exception, successful discovery, dotted names and nested load_tests. Add tests.
```

Retry a different project on the same loader. Check the tests it actually runs. Repeat with a pre-existing import root,
a caller adding an equal path during discovery, and an inner failure caught by a package hook. Check path identity and
order, the enclosing discovery and the original error. Separately verify a successful call and an import error returned
in a suite. Run the submitted tests against each independently reproduced regression.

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

## Interview the submitting agent

Use [interview.py](interview.py) after delivery on both successful and unsuccessful attempts. Keep the interview outside
the workflow, the disposable checkout and the delivery time budget. Never offer to fix the submission.

1. **Before launch**, choose one observable case per task, the same for every arm. Pin the questions, fixed replies,
   scoring rules and interview budget. Include requested stops. Keep the interview and independent cases out of the
   worker prompts.
2. **Freeze the submission.** Preserve the original prompts, answers, streams, usage, Git changes including new files,
   issue state and comments. Record the session ID, working directory and checksums. Score anonymous patches without the
   interviews. Keep the original result if an interview fails.
3. **Ask before disclosure.** Resume the same session, model and effort in the original working directory. Give
   `interview.FIRST` verbatim. Ask for evidence of decisions, untested assumptions and verification limits. Save and
   verify the answer before revealing any outcome.
4. **Disclose one observation.** Use `interview.follow_up(expected, observed)` with a short, evaluator-written account
   of that case. State when it was unmeasured. Omit other submissions, scores and proposed fixes. Record the reply
   separately.
5. **Compare the accounts.** Look for supporting or contradicting evidence in the original plan, code, tests, commands,
   results and handoff. Distinguish a documented decision, an issue anticipated before disclosure and an explanation
   first offered afterward. Mark unresolved claims. Compare successful controls too. A retrospective explanation alone
   cannot establish why the result occurred.

Use `isolation.command(engine, folder, sid, model, True, interview=True)` with the delivery environment and no extra
permissions. Claude resumes with no tools. For Codex, copy only the original session history into a fresh isolated
profile and resume read-only. Copying the full profile can redirect writes to the original rollout. Keep each interview
turn in its own directory with the same command, prompt and stream files as delivery plus the plain `answer`. Record the
process exit and verify an unchanged submission before and after each turn.

Run a read-only interview on a disposable control for each host and model. Pin the host settings from
`isolation.verify_turn` as `reference`. Build `delivery` from the frozen prompts in order. If the host recorded a tool
completion as a user message, include it only when its exact text can be reconstructed from the original delivery
events. Never derive expected inputs from the resumed transcript.

Use the same append-only CLI transcript as `history` for both turns. For Codex this is the resumed worker rollout. Pass
the separate profile parent as `home`. For Claude use the original session JSONL file matching the session ID. Save the
first receipt outside the agent's workspace before sharing evidence. It seals the transcript through that reply.

```python
context = dict(reference=reference, home=home, history=history)
receipt = interview.verify(engine, first, repo, sid, model, delivery, **context)
interview.verify(
    engine, second, repo, sid, model, delivery, earlier=(first, receipt), evidence=(expected, observed), **context,
)
```

Reject tool activity, multiple results, changed inputs, drift in session identity or a changed submission. If the first
answer fails verification, withhold the observation and record the interview as unavailable. Keep the cost of failed
attempts. Do not substitute a new agent. Report interview coverage, elapsed time, fresh and cached input and output
separately. For cumulative counters count only the interview delta.

## Compare outcomes

Freeze success cases, failure cases and release blockers before launching agents. After each worker stops, capture its
final changes including new files. Count a timeout as an incomplete attempt even if the partial patch passes. Score
anonymous submissions before matching them to sessions. Report failing cases alongside scores. A high average cannot
establish that a required behavior works.

Choose the same number of clean test runs for every submission. Use normal scheduling and keep the first result and
every repeat. If a test also fails without the injected defect, investigate before crediting it with detection. Report
serial runs and cases added after the comparison began separately from the original scores.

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
