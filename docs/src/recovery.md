# Interrupted Skill Recovery

Recovery uses the systems that already own state: Beads for tracked work and Git for repository state. dStack keeps no
separate execution ledger or recovery database.

After an interruption, invoke the `implement` skill again with the same task or group ID.

The agent compares the problem, accepted outcome, decisions and verification evidence in Beads with current edits,
commits and behavior. It reuses valid results and continues unfinished work under the same identity. If a decision has
changed enough to invalidate the plan, settle that difference before proceeding.

For example, if a session stopped after demonstrating a failing regression test, the new session should keep the test,
check that it still exposes the intended problem and finish the fix. A previously passing test needs another run when
the behavior it covers has changed.

## If work is blocked

| Symptom | Next action |
| --- | --- |
| Task missing | Check the repository and `bd where --json`. Locate the original workspace before trying the ID again. |
| Workspace found but unreadable | Run `bd status --json` and check `bd --version`. Use the compatible version or decide separately about migration. |
| Revision conflict | Reread the task with comments and check dependencies. Reconcile the change and recheck affected evidence before using the new revision. Never remove the guard to force a write. |
| Task blocked or claimed | Inspect `bd show <id> --json`. Wait for the dependency or coordinate with the owner before retrying. |
| Check unavailable or failing | Keep the edits. Address the reported prerequisite or failure and rerun the affected check. |

Once the obstacle is resolved, use `implement` with the same ID. If planning stopped before creating a task, retry
`plan` with the original request.

## Worktrees

Inspect native Beads worktrees with:

```bash
bd worktree list
bd worktree info
```

Create a separate worktree only when isolation is useful:

```bash
bd worktree create <name>
```

Consult `bd worktree --help` for version-specific options. Preserve interrupted Git operations and unrelated edits; a
new worktree is not a recovery mechanism for silently abandoning existing state.

## Beads state

Read task state through public `bd` commands. Do not grep or edit `.beads` storage to infer current ownership,
dependencies, or decisions. Do not reinitialize an unhealthy database as a repair strategy or implicitly upgrade it
while recovering unrelated work.

If a required check or external dependency is unavailable, record that limit rather than treating it as a pass. A useful
no-change recovery needs no empty commit.
