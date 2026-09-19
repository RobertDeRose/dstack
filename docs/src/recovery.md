# Interrupted Skill Recovery

Recovery uses the systems that already own state: Beads for tracked work and Git for repository state. dStack keeps no
separate execution ledger or recovery database.

After an interruption, invoke the `implement` skill again with the same task or group:

```text
/skill:implement <same-id>
```

The agent rechecks the selected Beads record, relevant comments when needed, the configured actor, and current Git
state. It continues unfinished accepted work rather than creating a replacement task or trusting a conversation summary
as authority.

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
