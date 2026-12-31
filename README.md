# dStack

dStack gives your coding agent a way to turn a problem into a small, tested change. Try this in a project where
`python3 hello.py` prints `hello`.

> **You** — Use `plan`. Support needs to know when hello.py runs. Plan a `--verbose` option to print `running hello.py`
> on the error stream. Keep the output that scripts read unchanged. Include a regression test and README usage.
>
> **Agent** — I'll send the diagnostic to stderr only for `--verbose` and document both commands. I'll test both modes
> so a missing diagnostic or extra text on stdout breaks the test. Approve, approve and implement, or revise the plan?
>
> **You** — Approve and implement.

The agent records the plan in Beads, the project's task tracker, then implements and reviews the change. It reports the
task ID, the checks it ran and how to try the result. Run `python3 hello.py --verbose 2>/dev/null` to see just what a
script receives. Expect `hello`.

Prefer to build later? Say **Approve** to record the plan and stop. Use `implement` with the task ID when ready.

dStack uses behavior-driven development. In this example, support sees a diagnostic only when requested and scripts
always receive `hello` on stdout. The agent uses those expectations to guide the change, tests and documentation.

The agent looks for existing behavior to reuse, keeps each rule in one place and leaves out speculative features.

Want the change in one turn? Say **Plan and implement** for a clear, low-risk, reversible change. The agent records the
plan in Beads and delivers it without asking again. You can request a proposal only, or say
**Plan and implement, but wait for my review before recording**. In the latter case, approving the plan resumes
delivery.

For uncertain, exploratory or consequential work, the agent asks you to confirm the goal before investigating and waits
for plan approval. Even a read-only check can be consequential if people rely on it to judge shared state. The agent
pauses if the scope or risk changes materially. Substantial or high-risk changes also need evidence that the test
catches the intended defect.

**[Start in an empty directory](docs/src/getting-started/index.md)** for the complete example, including setup and
verification.

## Install

Agent Skills are instructions your coding agent loads by name. You need Node.js and `npx`.

The installer replaces any skill with the same name and deletes its files. It can do this without asking when it detects
an agent. First list what your project and user account already have.

```bash
npx skills@latest list
npx skills@latest list --global
```

If either list includes a `dstack`, `setup-project`, `plan`, `implement`, `review-plan` or `audit-project` skill from
another source, back it up or leave that skill out of the installation.

Then install all six.

```bash
npx skills@latest add RobertDeRose/dstack --skill '*'
```

Add `--agent <name>` to target one agent and `--global` for a user-level installation.

```bash
npx skills@latest add RobertDeRose/dstack --agent <name> --global --skill '*'
```

For a partial install, include the shared `dstack` method explicitly. This example supports planning and delivery.

```bash
npx skills@latest add RobertDeRose/dstack --skill dstack --skill plan --skill implement
```

Tracked work requires Git and the [Beads CLI](https://github.com/gastownhall/beads) (`bd`). Planning requires Beads
1.2.2 or newer and offers local-only setup for new work with your permission. Use Beads 1.4.2 for revision-checked plan
edits and closure. On older versions without this feature, the agent can only recheck the task before writing.

With Python 3.9 or newer, the agent can use three [read-only helpers](docs/src/reference/skills.md#read-only-helpers) to
combine routine checks. Otherwise it runs the Git and Beads checks directly. A separate
[check-output helper](docs/src/reference/skills.md#check-output) keeps full test logs available while reporting the
status and any failure excerpts.

## Use

Name a skill in your request or use your agent's skill command.

| Skill | When to use it |
| --- | --- |
| `setup-project` | Choose a starting stack and create a project after approval. |
| `plan` | Turn a request or existing task into a plan with observable success criteria. |
| `implement` | Deliver or resume a task or group by ID. |
| `review-plan` | Get an optional independent review of a recorded plan. |
| `audit-project` | Check documentation against behavior before deciding what to change. |

Beads holds work and decisions. Git holds repository state. Your project supplies its own checks and conventions. See
[architecture](docs/src/architecture/index.md) and [interrupted work](docs/src/recovery.md).

By default, dStack searches source directly. To opt in to [CodeGraph](https://github.com/colbymchenry/codegraph) for one
task, ask “Use CodeGraph to trace callers of `loadConfig`.” You can also opt in through project instructions. dStack
verifies results in current source and falls back to direct search if the index is missing or stale.

## Develop

Only the `skills/` tree ships to users. After `mise install` and `hk install`, run the repository checks.

```bash
hk check -a
```

It runs the linters, the skill layout check, and a documentation build.

Use the [comparison exercises](evals/comparison.md) to evaluate the workflow on the same tasks with and without dStack.

## A brief history

dStack traces its roots to January 2026, when Nixstasis began using Spec Kit to plan features and define tests. In
April, atomixOS adopted OpenSpec and required code, specifications and documentation to agree before anyone could mark a
feature complete.

By May, Conduit had eight OpenCode commands for planning, reviewing and delivering features. Both atomixOS and Nixstasis
adopted them. On July 12, dStack v0.1.0 packaged that workflow as a standalone toolkit, with Beads replacing Markdown
task lists. It already shipped with installable skills. In September, dStack dropped its Python CLI and returned to a
set of portable Agent Skills.
