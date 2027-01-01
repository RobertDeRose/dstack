# Native Beads work

Use this for workspace setup, implementing tracked work, revising a recorded plan or recording approved remediation.
Beads is the authority for task state, dependencies, claims, decisions and completion.

## Locate the workspace

If preflight is unavailable, verify `git rev-parse --show-toplevel`, `git status --short --branch`, `bd --version`
(1.2.2+), `bd where --json` and `bd status --json` directly. On failure stop with cause and recovery steps. Only
confirmed missing tracking for new work has a setup path. Locate the original workspace for existing IDs.

Use `bd where --json` to identify the active workspace for the intended Git repository. Preserve valid worktree
redirects. An external override, unexpected location, migration, unhealthy workspace or ambiguous failure requires
diagnosis before proceeding. Explain the issue and how to retry. Never initialize as a repair.

For new local tracking, offer Beads' `--stealth` mode. This updates Git's local exclusions to keep Beads files out of
commits. Other clones will need their own setup. Ordinary initialization can create a Git commit. If the project needs
shared setup or this mode is unavailable, resolve setup separately before retrying.

Setup can still edit one tracked file. If a tracked `.gitignore` contains the line
`# Beads / Dolt files (added by bd init)`, stealth setup removes that section. Check for it with
`git grep -n 'added by bd init' -- .gitignore` and disclose the edit before asking for consent.

With explicit consent, recheck the repository, workspace and Git status. Run this at the intended root only if Beads
still reports no workspace.

```bash
bd init --stealth --non-interactive --init-if-missing --skip-agents --skip-hooks
```

Verify the resulting workspace with `bd where --json` and report unexpected Git changes. Stop on failure without falling
back to a different mode. Initialization grants no permission to create issues.

## Read only the selected work

Use `--compact` for routine context. For disputed evidence or richer metadata omit it. Reuse fresh
[task-context](../scripts/task-context) output from planning or run it once with the full ID. It includes the workspace,
Git status, selected issue, comments, membership in the complete native ready set and whether the issue is blocked.
Without the helper, verify the workspace, inspect Git status and use `bd show "$id" --include-comments --json`. Filter
broad results inside the tool call so only selected records enter the conversation.

## Revision guards

Read one issue at a time. Preserve the exact signed decimal `revision` from the reviewed issue. A claim is already
atomic and cannot take `--if-revision`. Its receipt may omit the revision. For an edit or close, a mismatch (exit 13)
leaves the issue unchanged. Review the updated issue, discussion and dependencies. Never substitute a newer revision
without reviewing the change.

Check installed help if a feature is missing. For older versions without inline comments use `bd comments "$id" --json`.
If revision guards are unsupported, recheck the issue immediately before the write and disclose that the check is not
atomic. Stop if freshness is uncertain. A missing revision on a capable version requires a fresh read.

## Verify each write once

After a claim, read the task once with `task-context ID --compact`. Treat null scope fields as unknown until verified.
For a single close, the read-only `task-context ID --result close` filter reads the native response on stdin. It never
runs the write. Without it use the example below.

Use the successful command's JSON to verify the exact ID and changed fields. Keep only the fields shown below in
context. Enable shell `pipefail` when filtering so Beads errors propagate. If `jq` or `pipefail` is unavailable, run the
native command through `--json` and inspect its result directly. If evidence is incomplete, stale or unexpected, inspect
`bd show "$id" --json` before continuing. Never blindly repeat a write.

## Readiness and claims

Use Beads' blocker-aware readiness. For one task use `in_ready` from the helper or query `bd ready --limit 0 --json` and
filter to that exact ID inside the same shell/tool invocation before returning output to the conversation. A
failed/truncated query is not readiness evidence, and an empty ready result is not completion.

Stop for a blocker or another actor's claim. Preserve the configured actor and resume their existing claim directly.
Otherwise claim only the selected authorized ready task atomically. Verify `in_progress` and that the assignee is the
current actor. Compare the current scope, design and acceptance with the approved task before editing. Resolve material
differences or claim conflicts before proceeding. Stop if the helper reports `blocked`. Without it, check that the exact
ID is absent from `bd blocked --json`. A claim succeeds even if a blocker was added after selection, and an in-progress
task never appears in `bd ready`, blocked or not. Reuse the verified claim during continuous work. A claim with
`lease_expires_at` can pass to another worker after that time. Renew it with `bd heartbeat "$id"`. Refresh the claim on
interruption, possible competing updates or lease expiry, and check the current agreement at close.

With `$s` set to the installed scripts directory, run

```bash
bd update "$id" --claim --quiet && "$s/task-context" "$id" --compact
```

Without the helper, read the task with `bd show "$id" --include-comments --json` after the claim.

Use `bd worktree` when isolation helps. Worktrees share the database and claims.

For a group, inspect current in-progress children first and use native parent/dependency readiness to select executable
work. Keep epics, decisions, gates, and historical lifecycle records as coordination state rather than implementing them
as code tasks. Older dStack feature molecules retain their existing records and blockers until an authorized migration.

## Record progress and completion

For unfinished work append evidence and the next action with `bd note "$id" "$handoff" --json`. Verify the returned ID
and notes. Older versions without `note` support `bd update "$id" --append-notes "$handoff" --json`.

For verified completion put the result and checks in the close reason once. Use the revision from the final review.
Verify `closed` and the recorded evidence.

```bash
set -o pipefail
BD_JSON_ENVELOPE=0 bd close "$id" --if-revision="$revision" --reason "$result_and_evidence" --json |
  jq -ce '.[] | {id,status,close_reason}'
```
