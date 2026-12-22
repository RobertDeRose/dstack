# Planning tools

Use this reference after `plan` has completed its preflight and the user has confirmed the intent. It holds the
repository and Beads mechanics for creating a durable plan.

## Protect current repository state

Capture the current Git state before repository research:

```bash
git status --short --branch
```

Planning is information gathering only: existing modifications and untracked files belong to the user, and repository
files stay as they are while the plan is built.

Inspect project-owned validation commands and configuration without running full builds or test suites. Run a focused
safe check only when its result is needed to determine scope, feasibility, compatibility, or the verification plan.

## Read existing Beads work

When the user references an existing Beads ID, read it with `bd show <id> --json`, and read its comments with
`bd comments <id> --json` when they may hold decisions the plan needs. Planning leaves existing task state as it is
unless the user asked for that exact Beads change.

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

Use `bd update <id> --description`, `--design`, `--acceptance`, and `--notes` when a field must be populated after
creation. Take any other flag from the installed `bd create --help` and `bd update --help`, including the parent
mechanism for an epic's children, which are created only after the parent exists.

After every create or update that establishes durable planning state, re-read the resulting issue with
`bd show <id> --json` and verify that the stored outcome, design, acceptance, notes, type, parent relationships, and IDs
match the approved plan.
