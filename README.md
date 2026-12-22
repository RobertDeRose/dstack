# dStack

dStack is a small collection of Agent Skills for setting up, planning, implementing, reviewing, and auditing software
changes without adding another workflow runtime or task database.

Beads owns tracked work and decisions. Git owns repository state. Target projects own their tests, builds,
documentation, and conventions. dStack contributes a shared engineering method and focused task skills. KISS, YAGNI,
separation of concerns, and DRY apply to the workflow itself.

## Skills

```text
skills/
  dstack/           shared method and progressively disclosed references
  setup-project/    requirements -> approved project scaffold
  plan/             intent -> smallest useful tracked work
  implement/        tracked work -> delivered, verified result
  review-plan/      optional independent plan review
  audit-project/    current system -> bounded recommendation
```

`setup-project`, `plan`, `implement`, `review-plan`, and `audit-project` declare `dstack` as a dependency. Dependency
metadata is advisory until the installer resolves it automatically, so install the shared skill with any selected task
skill.

## Install

Install all skills from the repository:

```bash
npx skills@latest add RobertDeRose/dstack --skill '*'
```

Add `--agent <name>` to target one harness and `--global` for a user-level installation:

```bash
npx skills@latest add RobertDeRose/dstack --agent <name> --global --skill '*' --yes
```

Or install only the shared method and one task skill:

```bash
npx skills@latest add RobertDeRose/dstack --skill dstack --skill plan
```

`plan` and `implement` use the native `bd` CLI for tracked work. dStack does not install, wrap, or replace Beads.
Worktree isolation uses native `bd worktree` when useful.

## Use

Invoke a skill by name with whatever your harness provides: a per-skill command where the harness registers one, or a
request that names the skill.

| Skill | Input |
| --- | --- |
| `setup-project` | Optional requirements |
| `plan` | A request or an existing Beads ID |
| `implement` | A task or group ID |
| `review-plan` | A task or group ID |
| `audit-project` | Optional scope |

The task skills load `dstack` for the shared method and disclose deeper references only when needed. There is no dStack
CLI, prompt-template launcher, installer, custom worktree helper, workflow database, or required feature lifecycle.

Deterministic helper scripts may live inside the skill that owns the operation when native tools do not already provide
it. The repository intentionally has no separate application/runtime layer.

## Develop

The repository keeps its maintainer tooling and documentation even though the distributable product is only the
`skills/` tree. After `mise install` and `hk install`, run:

```bash
hk check -a
```

It runs the linters, the skill layout check, and a documentation build.

Human-observed workflow exercises live under `evals/`; they complement the mechanical repository checks rather than
turning skill prose into a contract test.
