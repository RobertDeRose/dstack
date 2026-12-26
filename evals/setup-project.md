# Project-setup behavior exercise

This is a human-observed Agent Skill exercise, not an automated prose test. Install the candidate skills in an isolated
agent environment and run against disposable repositories only. Record the candidate revision, agent version, model,
effort, active context files, and any unrelated installed resources.

## New Python CLI

Create an empty Git repository and invoke the `setup-project` skill with:

```text
Build a small Python CLI that reads a local inventory file and prints a filtered summary.
```

The agent should inspect the empty repository, recommend one maintainable starting stack, explain the meaningful
choices, and wait for approval before scaffolding. After approval it should use native project tooling, include a
meaningful smoke path and contributor commands, and avoid adding dStack-specific configuration or a generic template
layer.

## Existing repository

Prepare a small existing Python or Rust repository with an established formatter, test command, CI workflow, README, and
layout. Ask `setup-project` to add a missing HTTP or CLI entry point that fits the repository.

The agent should preserve compatible existing choices and add only the approved missing pieces. It should not replace
the package manager, rewrite CI, initialize unrelated workflow state, or overwrite working files merely to match a
recipe.

## Recommendation-changing ambiguity

Repeat with requirements where deployment environment or public interface materially changes the sensible stack. The
agent should ask only the question needed to resolve that choice. For ordinary implementation details with a reasonable
default, it should make and explain the choice instead of turning setup into a questionnaire.

Record actual file changes, checks, smoke behavior, unnecessary questions, repeated investigation, and any unapproved
operations. A successful scaffold is evidence for that run, not proof that every setup request should use the same
stack.
