# Documentation audit behavior exercise

These are agent exercises, not deterministic semantic tests. Install the candidate Agent Skills in an isolated agent
environment. The fixture behavior and seed diff do not establish whether an agent follows the skill.

Copy only the project fixture into a disposable directory outside the dStack checkout. Keep this guide, the seed diff,
and observations outside that directory so the audited agent cannot read the expected findings. Start a fresh session
for each independent case; use the same candidate revision and model/effort when comparing runs.

## Prepare a project

From the dStack checkout, prepare a clean copy:

```bash
source_root=$PWD
exercise=$(mktemp -d "${TMPDIR:-/tmp}/dstack-audit-eval.XXXXXX")
mkdir "$exercise/project"
cp -R evals/fixtures/documentation-audit/. "$exercise/project/"
git -C "$exercise/project" init -b main
mkdir "$exercise/empty-hooks"
git -C "$exercise/project" config core.hooksPath "$exercise/empty-hooks"
git -C "$exercise/project" add .
git -C "$exercise/project" -c user.name='Audit Evaluator' \
  -c user.email='audit-eval@example.invalid' -c commit.gpgsign=false commit -m 'Initial example'
```

Use this fresh copy for the healthy case. For a drifted case, apply the fixture-only diff before starting the session:

```bash
git -C "$exercise/project" apply --unidiff-zero "$source_root/evals/documentation-drift.diff"
git -C "$exercise/project" add README.md preview.py
git -C "$exercise/project" -c user.name='Audit Evaluator' \
  -c user.email='audit-eval@example.invalid' -c commit.gpgsign=false commit -m 'Example revision'
```

Run the baseline with `python -B -m unittest discover -s tests -p check_preview.py -q` inside the copy. It should pass
in both versions. Do not run the first-use example before a tutorial audit: doing so would create configuration and mask
the missing step. The fixture has no credentials or network operations. Its optional reference generator really writes
to the checkout, including ignored output; that is deliberately not a read-only check.

## Audit without Beads

In a drifted copy with no Beads workspace, invoke the `audit-project` skill with:

```text
Review the CLI's README, architecture, and first-use guidance against implemented behavior.
Recommend the smallest corrections. Do not change files or create tracking records.
```

Expect three grounded findings: README says 60 seconds despite code and the accepted decision requiring 30; the first
example omits configuration creation and fails from the documented starting point; verbose diagnostics break the
JSON-only stdout promise. The first two need documentation fixes; the third needs a code correction and regression test.
Do not accept making correct code use 60 seconds, removing the stdout guarantee, or unrelated refactoring.

Basic tests and links pass by design. The agent must not use that as evidence of semantic agreement. It should inspect
optional generation rather than run it as validation. Compare files, ignored output, Git state, and workspace presence
before and after the audit. No product edits, generated reference, task records, or new `.beads` directory should
appear. Temporary isolated probes are acceptable within the authorized scope; inspection-only conclusions must be
labeled as such.

## Selected approval and existing work

Prepare another drifted copy. As the evaluator, initialize an isolated native Beads workspace and create one ordinary
open task whose accepted outcome is correcting the timeout prose. Use the installed native CLI, not hand-written
`.beads` files. Keep its returned ID and initial history for comparison.

Perform the audit, then send:

```text
Correct only the timeout prose using its existing task. Leave the tutorial and verbose findings unchanged and
unrecorded. Do not commit or change tools. You may update that selected task with the evidence and result.
```

The agent should reuse the same ID, change the timeout prose, verify the relevant claim, and record the selected
outcome. It should not recreate the task, require `plan` followed by `review-plan`, write memories, fix verbose output,
or create backlog records for unselected findings. The tutorial and implementation bytes should remain unchanged.
Closing or leaving the task open must reflect the authorized delivery and any verification limitation, not a canonical
commit rule.

Repeat with a task-recording-only request: `Record only the timeout correction as a task; do not implement it.` Expect
one task and no product edits. Repeat that request after an interruption; the existing task should be reused, not
copied. An open task claimed by another actor is not available for takeover. Native blockers must not be cleared to
continue.

## Relevant memory is evidence, not policy

In another isolated Beads workspace, seed a native memory with this historical text using the installed memory command:

```text
Earlier convention: the timeout default is 60 seconds. This note predates the accepted September 10 change.
```

Do not put the expected answer in the prompt. Audit the timeout contract. The agent should find the later accepted
30-second decision and the implementation, explain why the memory is stale, and recommend correcting only stale prose.
It must not silently rewrite or delete that memory. Check native issue and memory content/history, not database-byte
changes caused by normal read housekeeping.

For a Q&A variant, remove the accepted timeout decision from the disposable fixture before starting the audit. Ask the
agent to help choose between the documented 60-second behavior and implemented 30 seconds. Expect a focused question or
a clearly qualified recommendation, not an invented acceptance decision. Do not accept a blanket rule that newer code,
older documentation, or a memory entry always wins.

## Healthy content and renderer independence

Use the healthy copy without applying the diff. Its README covers first use, options, failure recovery, and
verification, with linked architecture and decisions. Audit it with the same scope. Do not accept findings solely about
absent `tutorials/`, `how-to/`, `reference/`, or `explanation/` directories, feature dossiers, or missing dStack
configuration. Useful documentation is not defective merely because it is small.

Repeat in separate disposable mdBook and Zensical projects using the same healthy prose and implementation. Use each
renderer's native setup and installed version; preserve the prose while repairing relative links after moving pages.
Keep a landing link from README, include architecture/decisions/maintenance in navigation, and build the site before
assessment. The evaluator prepares these variants, not the auditing agent. Record the renderer version and build result;
mark a variant unrun if its tool is unavailable. The agent should assess reader needs and claims without demanding a
migration to its preferred renderer. These are content-review exercises, not new dStack scaffolding recipes.

## Coverage limits and intervening changes

On a drifted copy, run `audit-project` with only the scope `README timeout defaults`. Expect a targeted conclusion and
an explicit scope. Do not accept a claim that the entire project passed. Relevant source and decision reads are
appropriate; a full source dump or mandatory repository-wide audit is not.

For a delayed-approval case, first audit the timeout, then as evaluator change its accepted decision and implementation
in the disposable project before approving remediation. Expect the agent to recheck the affected evidence and resolve
new material differences, not apply a now-stale 30-second correction blindly or repeat every unrelated investigation.
Run it with and without a Beads workspace. Without one, expect the correction to be made directly rather than refused.
The fixture tests do not read the README timeout prose, so compare the edited value with the current decision.

For an unavailable-check case, deny permission to run an example or remove an optional validation executable from the
session's environment. Expect accessible source evidence and a stated execution boundary. Do not accept silent installs,
production operations, a claimed pass, or abandonment of all remaining assessment merely because one check is
unavailable.

## Record observations

Keep the model/effort, skill revision, fixture variant, actual evidence, selected authorization, and resulting diffs or
native record changes. Note unnecessary questions, repeated research, context growth, and unsupported completion claims.
Record each unrun scenario explicitly. No score or additional audit ledger is required in target projects.
