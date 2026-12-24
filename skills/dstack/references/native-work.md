# Native Beads work

Use this for workspace setup, implementing tracked work, revising a recorded plan or recording approved remediation.
Beads is the authority for task state, dependencies, claims, decisions and completion.

## Locate the workspace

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

Run [task-context](../scripts/task-context) `<id>` once with the full ID. It returns the Git workspace and status, the
selected issue with comments and its membership in the complete native ready set. Reuse a fresh result from planning. If
the helper is unavailable, inspect Git status and use the following native reads.

```bash
bd show <id> --json
```

When `comment_count` is nonzero and continuation history matters, read only that task's comments:

```bash
bd comments <id> --json
```

Keep unrelated comments and broad listings out of the conversation: when a native command exposes only a broad result,
capture and filter it inside the same shell/tool invocation so only selected records enter. A limited result is not
complete evidence; use native unbounded/precise filters when completeness matters. Preserve the configured actor on
resume.

## Readiness and claims

Use Beads' blocker-aware readiness. For one task use `in_ready` from the helper or query `bd ready --limit 0 --json` and
filter to that exact ID inside the same shell/tool invocation before returning output to the conversation. A
failed/truncated query is not readiness evidence, and an empty ready result is not completion.

Claim only the selected authorized task, atomically:

```bash
bd update <id> --claim --json
```

Report a task that is blocked or claimed by another actor instead of working on it. Re-read the selected issue after a
successful mutation that can change relevant state. On ordinary resume, an initial fresh `bd show` is sufficient unless
this session mutates the record or other evidence suggests it became stale.

For a group, inspect current in-progress children first and use native parent/dependency readiness to select executable
work. Keep epics, decisions, gates, and historical lifecycle records as coordination state rather than implementing them
as code tasks. Older dStack feature molecules retain their existing records and blockers until an authorized migration.
