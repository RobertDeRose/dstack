# Getting Started

## Install the skills

dStack uses the standard Agent Skills repository layout. There is no Python package or dStack installer.

Install from GitHub with the Agent Skills CLI:

```bash
npx skills@latest add RobertDeRose/dstack
```

For a global Pi installation without prompts:

```bash
npx skills@latest add RobertDeRose/dstack -g -a pi --skill '*' -y
```

The task skills declare `dstack` as a dependency. Installers that do not resolve that metadata must install the shared
skill explicitly with a selected task skill:

```bash
npx skills@latest add RobertDeRose/dstack -g -a pi --skill dstack --skill plan -y
```

The installed directories are ordinary Agent Skills. No install step initializes Beads, changes Git hooks, writes target
project policy, or creates work.

Tracked planning and implementation require the public `bd` CLI. Use the project's existing Beads version and follow
Beads' own migration instructions when an upgrade is intentionally required; dStack does not install or upgrade Beads as
a side effect of a task.

## Use the native skill command

Pi registers installed skills as `/skill:<name>` commands. For a new or lightly initialized repository, start with an
optional setup recommendation:

```text
/skill:setup-project Build a small Python CLI for local inventory inspection.
```

`setup-project` inspects first and scaffolds only after the proposed stack is approved. It uses native language and
package-manager tools rather than a dStack template engine.

For tracked feature work, for example:

```text
/skill:plan Add --verbose to the existing CLI, preserve its default output, and update its tests and README usage.
```

The `plan` skill loads the shared `dstack` method, investigates only material uncertainty, and records the smallest
useful native Beads work. Planning does not implement the change. After approving the recorded scope, invoke:

```text
/skill:implement <task-id>
```

The implementation skill resumes/claims the selected work through Beads, uses an appropriate current workspace, delivers
the accepted outcome, runs project-owned checks, updates affected documentation, reviews the final result, and records
useful continuation evidence.

A small change can remain one ordinary task. Larger work can use native Beads parents, dependencies, or formulas when
those relationships are useful. There is no mandatory plan/review/approval/implement/close molecule.

## Beads and worktrees

When explicitly creating tracked work and no healthy Beads workspace exists, the planning guidance uses native
`bd init`. It does not install dStack policy into the target repository.

When worktree isolation materially helps implementation, use Beads' native worktree support:

```bash
bd worktree create feature-auth
bd worktree list
bd worktree info
```

Consult `bd worktree --help` for the installed version. Worktree creation does not grant task ownership or permission to
discard interrupted Git state.

## Optional review and audit

Review an existing plan when independent scrutiny is useful:

```text
/skill:review-plan <task-or-group-id>
```

Audit current documentation and behavior without modifying the project:

```text
/skill:audit-project Assess the MQTT API documentation against the implementation and accepted decisions.
```

An audit recommends the smallest justified correction. Approved remediation carries the existing evidence into tracked
work and implementation without requiring another planning cycle merely for formatting.

See [Skills and dependencies](../reference/skills.md) for repository layout and
[Audit documentation and behavior](../auditing.md) for audit boundaries.
