# Documentation

Current documentation explains how dStack works for users and maintainers. Beads records work and decision history;
those records are not a replacement for maintained user guidance. Historical feature designs are retained as history,
not validated as current publication artifacts.

## Review for readers and correctness

The maintained guide lives at `skills/dstack/references/documentation.md`. For routine changes `implement` verifies the
affected instructions directly. It uses the guide for substantial or conflicting guidance and reader journeys.
`review-plan` uses it to check that affected readers are covered, `audit-project` to reconcile documentation with
behavior, and `setup-project` for reader-facing setup. Those skills link to the shared guide instead of copying its
rubric. `plan` does not load it; it carries only the requirement that documentation is part of the deliverable.

[Diátaxis](https://diataxis.fr/) supplies reader perspectives: learning, doing a task, looking up reference, and
understanding. It is not a filesystem contract. Preserve an effective existing layout rather than requiring quadrant
directories, empty pages, or a particular renderer.

Mechanical checks establish facts such as successful rendering. Semantic review compares documentation with behavior and
accepted intent. Reader-focused review asks whether the intended audience can find and use the material. None
substitutes for the others.

Generated reference can reduce duplication but cannot independently establish intent. Historical decisions can explain a
contract but may have been superseded. Correct the faulty account rather than automatically rewriting documentation to
match code or code to match stale prose.

## This repository's book

Documentation under `docs/src/` uses mdBook:

```bash
mise run docs:build
mise run docs:serve
```

The hk documentation check builds into a temporary directory. Successful rendering is mechanical evidence only. Review
current installation, skill invocation, recovery, security, and architecture when those behaviors change.
