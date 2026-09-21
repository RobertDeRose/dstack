# Planning tools

Use this reference only after `plan` has completed its preflight and the user has confirmed the planning target.
It contains the repository and Beads mechanics needed to create a durable plan without loading implementation-only
claim, readiness, worktree, or completion guidance.

## Protect current repository state

Capture the current Git state before repository research:

```bash
git status --short --branch
```

Treat existing tracked modifications and untracked files as user state. Planning is information gathering only; do not
edit, stage, discard, reformat, or clean repository files while building the plan.

Use focused repository discovery. Prefer exact paths and symbols supplied by the user, then targeted `rg`, `git grep`,
`git log`, `git show`, or project-native inspection commands. Avoid broad recursive listings, generated build trees,
dependency directories, and historical searches unless they answer a concrete planning question.

Inspect project-owned validation commands and configuration, but do not run full builds or test suites merely to create
a plan. Run a focused safe check only when its result is needed to determine scope, feasibility, compatibility, or the
correct verification plan.

## Read Beads through the public CLI

When the user references an existing Beads ID, start with:

```bash
bd show <id> --json
```

If its returned metadata shows comments and those comments may contain decisions needed for the plan, read only that
issue's comments:

```bash
bd comments <id> --json
```

Do not inspect `.beads` storage directly. Do not claim, close, reopen, reprioritize, clear blockers, or otherwise change
existing task state during planning unless the user explicitly requested that exact Beads mutation as part of planning.

## Create durable work only after plan approval

Use ordinary Beads issue types:

- `bug` for broken behavior;
- `feature` for new functionality;
- `task` for bounded work such as tests, documentation, refactoring, or a feasibility spike;
- `chore` for maintenance such as dependency or tooling changes;
- `epic` for a large outcome with independently useful child work.

Prefer file-backed input for long Markdown descriptions or design text instead of complex shell quoting. Current Beads
supports `--body-file` for descriptions and `--design-file` for design content. Use `--json` for machine-readable
results.

For example:

```bash
bd create "<title>" --type <type> --body-file <description-file> --design-file <design-file> --json
```

Use the installed `bd create --help` and `bd update --help` before relying on optional flags beyond the common fields.
Use `bd update <id> --description`, `--design`, `--acceptance`, and `--notes` when a field must be populated after
creation.

For an epic, create children only after the parent exists and associate each child through the installed Beads parent
mechanism. Inspect `bd create --help` for the installed syntax instead of inventing dependency or parent flags.

After every create or update that establishes durable planning state, re-read the resulting issue with:

```bash
bd show <id> --json
```

Verify that the stored outcome, design, acceptance, notes, type, parent relationships, and IDs match the approved plan.

## Preserve only useful planning evidence

Durable context should contain conclusions and evidence anchors, not a transcript of the investigation. Preserve source
paths, public interfaces, relevant decision IDs, compatibility constraints, documentation impact, and verification
expectations when they materially help a fresh implementation session realign.

Do not duplicate the same statement across description, design, acceptance, and notes merely to make the record longer.
