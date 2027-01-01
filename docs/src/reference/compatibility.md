# Compatibility and migration

Current dStack is a standard Agent Skills repository. The former Python package, `dstack` executable, transactional Pi
resource installer, prompt-template aliases, and custom Git worktree helper have been removed.

## Installation

Replace Python/wheel installation with the Agent Skills CLI:

```bash
npx skills@latest add RobertDeRose/dstack --skill '*'
```

Invoke the skills by name through your harness instead of the old prompt names: `setup-project`, `plan`, `implement`,
`review-plan`, and `audit-project`.

Remove old managed prompt/skill copies with the mechanism that originally installed them or by reviewing and deleting
only resources you know came from the earlier dStack installer. Do not delete unrelated user skills or prompt files.

## Old Beads instructions

The former `dstack init` wrote `.beads/PRIME.md`. Beads prints that file from `bd prime` in place of its own guidance,
so agents can keep following commands that no longer exist. Check each project that used the old CLI.

```bash
head -1 .beads/PRIME.md
```

If the first line is `# dStack workflow contract` or `# dStack Beads context`, the file came from dStack. Move any
guidance your team added to another file, then delete `.beads/PRIME.md`. If you want to keep a custom `PRIME.md`, remove
only the dStack sections. Run `bd prime` to confirm the old text is gone. This doesn't change your issues, claims or
decisions.

## Worktrees and Beads

Use native `bd worktree` instead of `dstack worktree`. Current work continues to use existing Beads IDs, dependencies,
comments, claims, and decisions; no data migration to dStack-owned state is required.

`plan` replaces the earlier `/plan-feature`. `implement` works with ordinary tasks and useful groups. `review-plan` is
optional. `audit-project` assesses first and records remediation only after authorization. `/close-feature`, canonical
Task trailers, fixed lifecycle gates, formula equality, exported design publication, and required documentation commits
remain historical behavior, not current requirements.

Older `workflow:feature`, `feature:*`, `dstack:step:*`, and related Beads records can remain as history. Do not reopen
or rewrite them merely to match the current method; preserve unfinished real outcomes or agree on a targeted migration.
