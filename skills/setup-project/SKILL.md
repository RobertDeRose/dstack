---
name: setup-project
description: "Recommend and scaffold a small maintainable project setup after approval."
depends:
  - dstack
---

# Setup project

Before continuing, load and follow the sibling [dstack skill](../dstack/SKILL.md). If it is unavailable, stop and tell
the user to run `npx skills@latest add RobertDeRose/dstack --skill dstack --skill setup-project`; do not reconstruct the
shared method from memory.

Setup is a guided design-and-scaffold operation. Inspect the repository and supplied requirements before proposing
changes. Preserve established language, tooling, layout, contributor commands, CI, documentation, and commit conventions
unless changing them is part of the approved scope.

## Understand the project

Determine the intended users and outcome, deployment or execution environment, public interfaces, material operational
constraints, and maintenance context. For a new project, use an explicitly supplied name; otherwise derive a sensible
name from the current directory and ask only when naming is genuinely ambiguous. Ask only questions whose answers would
change the recommendation. Do not ask the user to choose implementation details that can be reasonably selected from the
accepted requirements and existing project conventions.

Use a maintained recipe when it fits:

- [Python CLI](references/recipes/python-cli.md)
- [Python HTTP API](references/recipes/python-http-api.md)
- [Rust CLI](references/recipes/rust-cli.md)

For other project types, research their current native tooling and official guidance.

## Recommend before scaffolding

Recommend one starting stack and explain why it fits. Name only material alternatives, omissions, and unresolved
choices. Include the proposed source layout, dependency/build tool, checks, smoke test, contributor commands, CI,
documentation approach, and hook mechanism when hooks are useful.

Create or overwrite project files only after the user approves the recommendation, or when the request already
explicitly authorizes the same concrete stack and changes.

## Scaffold with native tools

Use the language/package manager and repository-native configuration directly, and prefer project-local dependencies and
lockfiles. Machine-global installs and initializing Git or rewriting its history need separate authorization.

For an existing repository, including a rerun of this skill, add only missing approved pieces and report incompatible or
ambiguous existing choices instead of replacing them.

Use [behavioral testing](../dstack/references/testing.md) for smoke/regression checks and
[documentation review](../dstack/references/documentation.md) for reader-facing setup. Keep `AGENTS.md` short and
referential when the project uses one. Generated API/reference material complements, rather than replaces,
human-oriented usage and architecture explanation.

## Verify and report

Run the project-owned checks and at least one meaningful smoke path for the approved scaffold. CI should invoke the same
checks contributors use locally instead of defining a second validation workflow. Report what was created or changed,
actual verification, remaining setup choices, and any operation that was not run.
