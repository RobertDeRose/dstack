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

For an existing ID, [task-context](../scripts/task-context) `<id>` includes Git status, the task and comments. The
native equivalents are `git status --short --branch`, `bd show <id> --json` and `bd comments <id> --json`.

## Check what changed during approval

While gathering evidence, run [check-changes](../scripts/check-changes) with the repository-relative files you rely on.
Include each relevant `--issue ID` and `--memory TERM` search. Keep the compact JSON in context. For example, with
`scripts` pointing to the installed dstack scripts directory, run the first command before presenting the plan and the
second after approval, before any write.

```bash
"$scripts/check-changes" --memory timeout README.md src/config.py
"$scripts/check-changes" --since "$previous_json"
```

Pass the original JSON literally or via `--since -` on stdin. With `{"changed":{}}`, reuse the evidence. Otherwise
inspect the named changes, including Git status and HEAD for a Git change. Decide whether the plan still holds. Check
any uncovered assumptions directly. Without a baseline, recheck the relevant sources and Git and Beads state manually.
Never take the initial snapshot after approval as proof that the plan is current.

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

For a short plan, set the fields together and use the returned ID for readback.

```bash
bd create "$title" --type "$type" --description "$problem" --design "$plan" --acceptance "$checks" --notes "$notes" --silent
```

Use `bd update <id> --description`, `--design`, `--acceptance`, and `--notes` when a field must be populated after
creation. Take any other flag from the installed `bd create --help` and `bd update --help`, including the parent
mechanism for an epic's children, which are created only after the parent exists.

After each create or update, verify the stored outcome, design, acceptance, notes, type, parent relationships and ID
against the approved plan. For immediate delivery, use `task-context <id>` once for both readback and implementation
selection. For recording alone use `bd show <id> --json`.
