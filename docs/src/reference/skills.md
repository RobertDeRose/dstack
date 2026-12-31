# Skills and dependencies

The repository exposes six sibling Agent Skills under `skills/`.

| Skill | Responsibility |
| --- | --- |
| `dstack` | Shared engineering method and progressive-disclosure references. |
| `setup-project` | Recommend and scaffold a small maintainable project setup after approval. |
| `plan` | Turn a request into verifiable behavior examples. Record authorized work and carry delivery permission forward. |
| `implement` | Deliver or resume selected work, verify the user's outcome and show how to try it. |
| `review-plan` | Review an existing plan and recommend the smallest useful revision. |
| `audit-project` | Assess documentation/behavior and recommend bounded corrections. |

`setup-project`, `plan`, `implement`, `review-plan`, and `audit-project` declare:

```yaml
---
depends:
  - dstack
---
```

Dependency metadata describes the relationship, but a consumer must not assume every Agent Skills installer resolves it.
Each dependent skill therefore checks for its sibling `dstack/SKILL.md` before acting. Installers without dependency
resolution should install `dstack` and the selected task skill together.

The Agent Skills CLI installs into each harness's own skills location. Without `--agent` it installs for the harnesses
it detects; `--agent <name>` selects one, and `--global` installs at user level.

The installer replaces any skill with the same name and deletes its files. It can do this without asking when it detects
an agent. First list what your project and user account already have. Don't filter by agent, because agents can share a
skills folder.

```bash
npx skills@latest list
npx skills@latest list --global
```

If either list includes a `dstack`, `setup-project`, `plan`, `implement`, `review-plan` or `audit-project` skill from
another source, back it up or leave that skill out of the installation.

A user-level installation of all dStack skills for one harness is:

```bash
npx skills@latest add RobertDeRose/dstack --agent <name> --global --skill '*'
```

A selected installation is:

```bash
npx skills@latest add RobertDeRose/dstack --agent <name> --global --skill dstack --skill audit-project
```

Each harness invokes installed skills in its own way. dStack ships no prompt-template aliases or launcher; the skills
refer to each other by name and leave invocation syntax to the harness.

## Read-only helpers

The shared skill includes three optional scripts that leave Git and Beads unchanged in `dstack/scripts/`. Run them from
the target repository using the path to the installed skill. They use Python 3.9 or newer with the standard library. If
unavailable, the agent can perform the equivalent checks with Git and Beads.

| Command | Result |
| --- | --- |
| `preflight [--plan]` | Git root, Beads version and readable workspace. Planning also returns Git status and the native issue count (null if unknown). Only `missing_workspace` indicates absent tracking. |
| `task-context ID [--compact]` | Git status, task with comments, workspace, membership in the complete native ready set and whether the task is blocked. Compact mode keeps scope, ownership, claim expiry, relationships and the issue revision when present. |
| `task-context ID --result claim` or `--result close` | Filter a single native JSON write result from standard input. Performs no Git or Beads operations. |
| `check-changes [--save] [--workspace] [--issue ID] [--memory TERM] FILE...` | JSON fingerprints of Git state and selected evidence. Include the Beads workspace and issue count even for files alone with `--workspace`. |

Before Beads 1.4, reading a task also marks it as the last one touched. An interactive `bd update` or `bd close` without
an ID then acts on the task the agent just read. Pass the ID explicitly on those versions.

For example, set `scripts` to the installed directory. Run the first command before reading the selected evidence. Pass
its `since` value intact as a quoted argument to the second after approval.

```bash
"$scripts/check-changes" --save --workspace README.md src/config.py
"$scripts/check-changes" --since "$since"
```

`--save` stores the fingerprints in a private temporary file outside the repository. Retain the original reference,
including the leading `@`, file path and trailing digest. A missing or altered file requires a manual recheck. Remove
the temporary file after the decision. Without `--save`, pass the original JSON via `--since` or via stdin and
`--since -`.

Paths are relative to the repository root, even when you run the helper from a subdirectory. If a selected file doesn't
exist, `--save` names it in `missing`, and the inline JSON shows `null` for it. This is expected for a file the plan
will create. Otherwise correct the path and capture again before relying on the result. The comparison would report no
change for the wrong path, even if the intended file changed.

Only rely on successful commands. The comparison returns `{"changed":{}}` when everything checked still matches. It
reports changes to the repository root, Git branch, HEAD or status, selected files, issues, memory results and the
workspace used for Beads queries. It checks repository-relative regular files, including local changes and missing
files. `issue_count` changes when someone adds or deletes a task, which may already cover the planned outcome. One
deletion and one addition cancel out. Check symlinks, external decisions and any other relevant unselected evidence
separately. A change requires inspection. The agent determines whether it affects the approved plan.

Beads can grant a claim on a task that became blocked after you selected it. Run `task-context ID --compact` after
claiming and stop if `blocked` is true. `in_ready` is false for every claimed task, so it can't show this.

After a native claim or close, use `--result` only with a shell that has `pipefail` enabled. The filter checks the full
ID and expected status. Compare the claim's assignee and plan fields with the current actor and approved work. For a
close, verify the returned reason. Inspect the full native JSON for complex work or missing fields. If either command
fails, check `bd show ID --json` before deciding what to do. The write may already have succeeded.

A claim may omit the revision. Before closing, read `bd show ID --include-comments --json` and review the current scope,
owner, blockers and discussion. Preserve the exact signed revision for `--if-revision` on plan updates and closure. If
the write conflicts, [reconcile the change](../recovery.md#if-work-is-blocked) first. Older Beads versions without that
flag require an immediate recheck and leave a race between reading and writing.

## check-output

Use this separate Python 3.9+ helper for an authorized command with verbose output. Run from the project as you would
normally. For example, in a Python project using unittest, with `scripts` set to the installed helper directory, run

```bash
"$scripts/check-output" --quiet python3 -m unittest discover -v
```

It runs one command with the supplied arguments, without a shell. The check retains its normal permissions and side
effects. Inspect commands before running them. Keep the log private if the output could contain sensitive data.

The helper prints the path to a temporary log containing combined stdout and stderr, then the exit status and up to
three final nonblank lines on success. With `--quiet` a successful check prints only the path and status. Read the log
to confirm coverage and skips where relevant. On failure it shows up to four early diagnostic matches and five final
lines. Excerpts show line numbers and clip long lines. Inspect the log around a reported line if needed. A missing
diagnostic in the excerpt does not mean there were no failures.

The helper returns the check's exit status, or 128 plus the signal number after signal termination. If a successful
check loses its log, the helper reports the problem and returns 1. A missing program returns 127 and other launch errors
return 126. The caller owns log retention. Save necessary evidence in a durable location and remove disposable logs
after use. If the helper is unavailable, use the project's own reporting or capture a log directly and check the
original exit status.
