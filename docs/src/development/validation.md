# Testing and validation

There is no Python package or executable dStack runtime to unit-test. Validation has two distinct boundaries.

## Mechanical repository checks

Run:

```bash
hk check -a
```

This one command runs the linters and formatters in check mode, `scripts/check-skill-layout.sh`, and an mdBook build
into a temporary directory. Together they establish the maintained skill layout, formatting, configuration validity, and
documentation renderability. The Skills GitHub workflow separately verifies that the public Vercel installer discovers
and installs all six skills with their support files. None of these checks establishes that an agent follows the
engineering method correctly.

Do not add tests that grep or parse `SKILL.md` merely to freeze wording, headings, paths, or policy sentences. The
shared behavioral testing guide at `skills/dstack/references/testing.md` applies to any future executable helper: test
its consumer-visible behavior, not source text or private structure.

## Agent evaluations

Start with `evals/comparison.md`. Use `python3 -I evals/compare.py prepare hello` from the repository root to create a
disposable Git project. The helper also prepares a delayed-approval fixture and a local copy of Python's `unittest`. Its
`check-hello` command runs the delivered CLI and reports both output streams and exit codes. This optional maintainer
tool requires Git and Python 3.12 or newer. It leaves skill installation, model execution and Beads to the evaluator.

Compare the same tasks with and without dStack. Use `evals/` for additional project setup, ordinary tracked work,
documentation auditing and recovery exercises. Run them through the actual consuming agent and record the model, effort,
repository state, installed skills, elapsed time, context/compaction behavior, meaningful findings, repeated research,
and final result.

An evaluation document or fixture is not proof that the skill passed. Do not label an unrun exercise as successful. When
a workflow run behaves poorly, reconsider the method and responsibility boundaries before adding another permanent rule
for the observed incident.
