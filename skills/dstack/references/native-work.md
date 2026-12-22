# Native Beads work

Use this when implementing tracked work, revising a recorded plan, or recording approved remediation. Beads is the
authority for task state, dependencies, claims, decisions, and completion.

## Read only the selected work

Use explicit IDs and JSON output. Start with:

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

Reuse the existing workspace found through `bd where --json`. When none exists, stop and tell the user that Beads is not
initialized for this repository. Initialize only when the user explicitly asks for it:

```bash
bd init --quiet --non-interactive --init-if-missing --skip-agents --skip-hooks
```

Report an unhealthy workspace, an external `BEADS_DIR`, or a pending database migration to the user; reinitializing,
overriding, or migrating is their decision.

## Readiness and claims

Use Beads' blocker-aware readiness. For one selected task, query the complete ready set with `bd ready --limit 0 --json`
and filter to that exact ID inside the same shell/tool invocation before returning output to the conversation. A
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
