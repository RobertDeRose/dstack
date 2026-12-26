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
Git status, selected issue, comments and membership in the complete native ready set. Without the helper, verify the
workspace, inspect Git status and use `bd show "$id" --json` plus `bd comments "$id" --json` for relevant history.
Filter broad results inside the tool call so only selected records enter the conversation.

## Verify each write once

For a single claim or close, the read-only `task-context ID --result claim` or `--result close` filter reads the native
response on stdin. It never runs the write. Treat missing scope fields as unknown until verified. Without these modes
use the examples below.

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
current actor. Compare the returned scope, design and acceptance with the approved task before editing. Fetch missing
fields and resolve material differences or claim conflicts before proceeding. Reuse the verified claim during continuous
work. A second task lookup is needed only when evidence is incomplete, inconsistent or potentially stale, including
after interruptions, possible competing updates or an expired lease.

```bash
set -o pipefail
bd update "$id" --claim --json | jq -ce '.[] | {id,status,assignee,description,design,acceptance_criteria}'
```

Use `bd worktree` when isolation helps. Worktrees share the database and claims.

For a group, inspect current in-progress children first and use native parent/dependency readiness to select executable
work. Keep epics, decisions, gates, and historical lifecycle records as coordination state rather than implementing them
as code tasks. Older dStack feature molecules retain their existing records and blockers until an authorized migration.

## Record progress and completion

For unfinished work append the handoff and verify it was recorded.

```bash
set -o pipefail
bd update "$id" --append-notes "$handoff" --json | jq -ce '.[] | {id,status,notes}'
```

For verified completion put the result and checks in the close reason once. Verify `closed` and the recorded evidence.

```bash
set -o pipefail
bd close "$id" --reason "$result_and_evidence" --json | jq -ce '.[] | {id,status,close_reason}'
```
