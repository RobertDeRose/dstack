# Developing dStack

Build a portable engineering method, not a second workflow engine. Apply KISS, YAGNI, separation of concerns, and DRY.
Beads owns tracked work and decisions. Git owns repository state. Project tools own validation. The host owns agent
execution.

The distributable product is the standard Agent Skills tree under `skills/`. `skills/dstack/SKILL.md` owns the shared
method and references; `setup-project`, `plan`, `implement`, `review-plan`, and `audit-project` own only their specific
transformation. Do not duplicate shared policy into every skill or add instructions for each observed model failure.

Use native Beads and Git behavior instead of wrapping it. In particular, use `bd` for Beads state and `bd worktree`
for worktree management. Do not inspect `.beads` storage as a substitute for the public CLI, add a dStack state
database, reimplement readiness, or recreate the removed Python installer/CLI.

A skill-local `scripts/` directory is appropriate only when a repeatable operation has one useful mechanical
implementation that native tools do not already provide. Scripts remain thin helpers owned by the skill that needs
them; they do not become another orchestration layer.

Historical feature documents under `docs/src/features/` describe earlier dStack implementations. Keep current guidance
in the README, architecture, getting-started, and development documentation consistent with the live `skills/` tree.

Use [behavioral testing](skills/dstack/references/testing.md) when evaluating executable behavior. Agent instruction
quality is evaluated by running representative skills, not by tests that grep or parse skill prose.

Run repository checks with:

```bash
hk check -a
```

It runs the linters, the skill layout check, and a documentation build.

Manual/model workflow scenarios live under `evals/`. Do not claim an unrun evaluation passed. Avoid refreshing
unrelated tool pins during a scoped change.
