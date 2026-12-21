# Native Beads work

Use this when planning, implementing, or recording approved remediation. Beads is the authority for task state,
dependencies, claims, decisions, and completion. dstack does not mirror that state. Read and mutate Beads through the
public `bd` CLI; do not grep, parse, or edit `.beads` storage to infer current state.

## Read only the selected work

Use explicit IDs and JSON output. Start with:

```bash
bd show <id> --json
```

When `comment_count` is nonzero and continuation history matters, read only that task's comments:

```bash
bd comments <id> --json
```

Do not load unrelated comments or broad listings by default. If a native command exposes only a broad result, capture
and filter it inside the same shell/tool invocation so only selected records enter the conversation. A limited result is
not complete evidence; use native unbounded/precise filters when completeness matters. Preserve the configured actor on
resume.

Reuse the existing workspace found through `bd where --json`. When none exists, stop and tell the user that Beads is not
initialized for this repository. Initialize only when the user explicitly asks for it:

```bash
bd init --quiet --non-interactive --init-if-missing --skip-agents --skip-hooks
```

Do not initialize during assessment or merely to view work, repair an unhealthy workspace by reinitializing it, override
an external `BEADS_DIR`, or implicitly migrate the database.

## Readiness and claims

Use Beads' blocker-aware readiness rather than calculating it in dStack. For one selected task, query the complete ready
set with `bd ready --limit 0 --json` and filter to that exact ID inside the same shell/tool invocation before returning
output to the conversation. A failed/truncated query is not readiness evidence.

Claim only the selected authorized task, atomically:

```bash
bd update <id> --claim --json
```

Re-read the selected issue after a successful mutation that can change relevant state. On ordinary resume, an initial
fresh `bd show` is sufficient unless this session mutates the record or other evidence suggests it became stale. Never
force ownership, clear blockers, or treat an empty ready result as completion.

For a group, inspect current in-progress children first and use native parent/dependency readiness to select executable
work. Keep epics, decisions, gates, and historical lifecycle records as coordination state rather than implementing them
as code tasks. Older dStack feature molecules retain their existing records and blockers until an authorized migration.
