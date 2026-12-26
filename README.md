# dStack

dStack gives your coding agent a way to turn a problem into a small, tested change. Try this in a project where
`python3 hello.py` prints `hello`.

> **You** — Use `plan`. Support needs to know when hello.py runs. Add `--verbose` to print `running hello.py` on the
> error stream. Keep the output that scripts read unchanged. Include a regression test and README usage.
>
> **Agent** — I'll send the diagnostic to stderr only for `--verbose` and document both commands. I'll test both modes
> so a missing diagnostic or extra text on stdout breaks the test. Approve, approve and implement, or revise the plan?
>
> **You** — Approve and implement.

The agent records the plan in Beads, the project's task tracker, then implements and reviews the change. It reports the
task ID, the checks it ran and how to try the result. Run `python3 hello.py --verbose 2>/dev/null` to see just what a
script receives. Expect `hello`.

Prefer to build later? Say **Approve** to record the plan and stop. Use `implement` with the task ID when ready.

For a small, low-risk change, a request that settles the scope, expected behavior and constraints confirms intent. For
uncertain, exploratory or consequential work, the agent asks you to confirm the goal before investigating. You can also
ask for that extra checkpoint. Ask for a proposal only to stop there. You always review the plan before it becomes a
task. For one routine change, the agent can go straight from that approval to a single Bead, a regression test and
delivery if you requested it. Substantial or high-risk changes also need evidence that the test catches the intended
defect.

**[Start in an empty directory](docs/src/getting-started/index.md)** for the complete example, including setup and
verification.

## Install

Agent Skills are instructions your coding agent loads by name. Install all six with Node.js and `npx`.

```bash
npx skills@latest add RobertDeRose/dstack --skill '*'
```

Add `--agent <name>` to target one agent and `--global` for a user-level installation.

```bash
npx skills@latest add RobertDeRose/dstack --agent <name> --global --skill '*' --yes
```

For a partial install, include the shared `dstack` method explicitly. This example supports planning and delivery.

```bash
npx skills@latest add RobertDeRose/dstack --skill dstack --skill plan --skill implement
```

Tracked work requires Git and the [Beads CLI](https://github.com/gastownhall/beads) (`bd`). Planning requires Beads
1.2.2 or newer and offers local-only setup for new work with your permission. With Python 3.9 or newer, the agent can
use three [read-only helpers](docs/src/reference/skills.md#read-only-helpers) to combine routine checks. Otherwise it
runs the Git and Beads checks directly. A separate [check-output helper](docs/src/reference/skills.md#check-output)
keeps full test logs available while reporting the status and any failure excerpts.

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
task lists. In September, dStack dropped its Python CLI and began shipping as a set of portable Agent Skills.
