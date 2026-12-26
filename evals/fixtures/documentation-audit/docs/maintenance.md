# Maintain generated reference

The hand-written guide is maintained in README. When preparing a release, an optional command creates a reference
snapshot:

```bash
python -B tools/refresh_docs.py
```

This overwrites `docs/generated-reference.md` in the checkout. It is a generation step, not a read-only documentation
check, and is unnecessary for running the tests. Review generated output before publishing it. There is no deployment
step in this project.
