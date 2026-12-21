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

Representative workflow exercises live under `evals/`. They cover project setup, ordinary tracked work, documentation
auditing, and the integrated method. Run them through the actual consuming agent and record the model, effort,
repository state, installed skills, elapsed time, context/compaction behavior, meaningful findings, repeated research,
and final result.

An evaluation document or fixture is not proof that the skill passed. Do not label an unrun exercise as successful. When
a workflow run behaves poorly, reconsider the method and responsibility boundaries before adding another permanent rule
for the observed incident.
