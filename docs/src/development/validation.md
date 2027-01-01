# Testing and validation

Check repository structure, executable helpers and agent behavior separately.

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

## Helper behavior

Run `python3 -I -B -m unittest discover -s evals -v` with Git, Python 3.9+ and Beads on the path. The tests use
disposable repositories and isolated temporary directories. The output checks exercise success, failure, large
diagnostics, argument forwarding and signal termination through the installed-style command. The tests that need Beads
skip when it is missing. The Skills workflow installs it and fails if any test is skipped. Follow
`skills/dstack/references/testing.md` and exercise behavior through the command interface. Avoid tests that grep or
parse skill prose.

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
