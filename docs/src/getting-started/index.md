# Getting Started

## Install the skills

dStack uses the standard Agent Skills repository layout. There is no Python package or dStack installer.

Install from GitHub with the Agent Skills CLI:

```bash
npx skills@latest add RobertDeRose/dstack --skill '*'
```

For a user-level installation for one harness, without prompts:

```bash
npx skills@latest add RobertDeRose/dstack --agent <name> --global --skill '*' --yes
```

The task skills declare `dstack` as a dependency. Installers that do not resolve that metadata must install the shared
skill explicitly with a selected task skill:

```bash
npx skills@latest add RobertDeRose/dstack --agent <name> --global --skill dstack --skill plan --yes
```

The installed directories are ordinary Agent Skills. No install step initializes Beads, changes Git hooks, writes target
project policy, or creates work.

Tracked planning and implementation require the public `bd` CLI and an initialized Beads workspace. `plan` requires
Beads 1.2.2 or newer and stops when `bd` is missing, older, or not initialized for the repository. Follow Beads' own
migration instructions when an upgrade is intentionally required; dStack does not install, upgrade, or initialize Beads
as a side effect of a task.

## Invoke a skill

How a skill is invoked depends on the harness: some register a command for each installed skill, and others load a skill
when a request names it. The examples below show only the request given to the named skill.

For a new or lightly initialized repository, start with an optional setup recommendation from `setup-project`:

```text
Build a small Python CLI for local inventory inspection.
```

`setup-project` inspects first and scaffolds only after the proposed stack is approved. It uses native language and
package-manager tools rather than a dStack template engine.

For tracked feature work, give `plan` a request, for example:

```text
Add --verbose to the existing CLI, preserve its default output, and update its tests and README usage.
```

The `plan` skill first restates the request and waits for you to confirm or correct it. It then loads the shared
`dstack` method, investigates only what the confirmed request needs, and presents a concise plan. Beads records are
created, or existing ones updated, only after you approve that plan. Planning does not implement the change. To
implement the recorded work, invoke the `implement` skill with the task ID.

The implementation skill resumes/claims the selected work through Beads, uses an appropriate current workspace, delivers
the accepted outcome, runs project-owned checks, updates affected documentation, reviews the final result, and records
useful continuation evidence.

A small change can remain one ordinary task. Larger work can use native Beads parents, dependencies, or formulas when
those relationships are useful. There is no mandatory plan/review/approval/implement/close molecule.

## Beads and worktrees

The skills do not initialize Beads on their own. Run native `bd init` in the repository before planning tracked work, or
ask the agent explicitly to initialize it. dStack installs no policy into the target repository.

When worktree isolation materially helps implementation, use Beads' native worktree support:

```bash
bd worktree create feature-auth
bd worktree list
bd worktree info
```

Consult `bd worktree --help` for the installed version. Worktree creation does not grant task ownership or permission to
discard interrupted Git state.

## Optional review and audit

Review an existing plan when independent scrutiny is useful by invoking `review-plan` with the task or group ID.

Audit current documentation and behavior without modifying the project by giving `audit-project` a scope:

```text
Assess the MQTT API documentation against the implementation and accepted decisions.
```

An audit recommends the smallest justified correction. Approved remediation carries the existing evidence into tracked
work and implementation without requiring another planning cycle merely for formatting.

See [Skills and dependencies](../reference/skills.md) for repository layout and
[Audit documentation and behavior](../auditing.md) for audit boundaries.
