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

Setup is a guided design-and-scaffold operation, not a template engine. Inspect the repository and supplied requirements
before proposing changes. Preserve established language, tooling, layout, contributor commands, CI, documentation, and
commit conventions unless changing them is part of the approved scope.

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

Other project types are supported. Research their current native tooling and official guidance as needed rather than
forcing one of these recipes or inventing a generic framework abstraction.

## Recommend before scaffolding

Recommend one starting stack and explain why it fits. Name only material alternatives, omissions, and unresolved
choices. Include the proposed source layout, dependency/build tool, checks, smoke test, contributor commands, CI,
documentation approach, and hook mechanism when hooks are useful.

Do not create or overwrite project files until the user approves the recommendation, unless the request already
explicitly authorizes the same concrete stack and changes. After approval, ordinary scaffolding inside that scope does
not need repeated confirmation.

## Scaffold with native tools

Use the language/package manager and repository-native configuration directly. Prefer project-local dependencies and
lockfiles. Do not add a `dstack.toml`, duplicate command catalogue, template-composition layer, or custom workflow
state. Do not install unrelated machine-global tools, initialize or rewrite Git history, publish packages, deploy
services, or contact production without separate authorization.

For an existing repository, add only missing approved pieces and report incompatible or ambiguous existing choices
instead of replacing them. A rerun is an inspection of current setup and gaps, not an overwrite mode.

Use [behavioral testing](../dstack/references/testing.md) for smoke/regression checks and
[documentation review](../dstack/references/documentation.md) for reader-facing setup. Keep `AGENTS.md` short and
referential when the project uses one. Generated API/reference material complements, rather than replaces,
human-oriented usage and architecture explanation.

## Verify and report

Run the project-owned checks and at least one meaningful smoke path for the approved scaffold. CI should invoke the same
checks contributors use locally instead of defining a second validation workflow. Report what was created or changed,
actual verification, remaining setup choices, and any operation that was not run.
