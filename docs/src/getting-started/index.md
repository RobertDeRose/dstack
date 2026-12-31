# Getting Started

Give your coding agent a small task, approve the approach and check the result yourself. This example adds a diagnostic
to a Python command without changing the output other scripts consume.

## Prepare the example

Use a Unix-like shell with Git, Python 3, Node.js with `npx`, and an agent that supports Agent Skills. A skill is a set
of instructions the agent can load by name. For tracked work, install [Beads](https://github.com/gastownhall/beads), a
task tracker with a command-line tool called `bd`. Planning requires version 1.2.2 or newer.

Start outside any existing repository. Create an empty directory for the example. If the name is taken, choose a
different one before proceeding.

```bash
mkdir hello-demo && cd hello-demo
```

Inside that empty directory, create a Git repository and the example. The script should print `hello`.

```bash
git init
printf 'print("hello")\n' > hello.py
printf '# Hello\n\nRun `python3 hello.py` to print `hello`.\n' > README.md
python3 hello.py
bd --version
```

## Install the skills

From the example directory, run the Agent Skills installer and select your agent.

```bash
npx skills@latest add RobertDeRose/dstack --skill '*'
```

For a user-level installation for one agent, replace `<name>` with its installer name and use the commands below
instead. The installer replaces any skill with the same name and deletes its files, sometimes without asking. First
check the list for a `dstack`, `setup-project`, `plan`, `implement`, `review-plan` or `audit-project` skill from another
source. Back it up or leave that skill out.

```bash
npx skills@latest list --global
npx skills@latest add RobertDeRose/dstack --agent <name> --global --skill '*'
```

For a partial install, include the shared `dstack` skill explicitly. The example uses these three skills.

```bash
npx skills@latest add RobertDeRose/dstack --skill dstack --skill plan --skill implement
```

Open the project in a fresh agent session. Name the skill in your request or use your agent's skill command. If a skill
is unavailable, check the selected agent and installation scope, then reload its skills.

## Plan the change

Give the agent this request.

```text
Use plan. Support needs to tell when hello.py runs without breaking scripts that read its output.
Plan a --verbose option that writes "running hello.py" to stderr. Keep default output unchanged.
Include a CLI regression test and README usage. Leave changes uncommitted.
```

The normal output stream (`stdout`) feeds other scripts. The error stream (`stderr`) carries diagnostics separately.

For a new project, the agent offers local-only Beads setup. Say **Yes, initialize Beads locally here** for this example.
Beads' `--stealth` option uses local Git exclusions to keep tracking files out of commits. Other clones need their own
setup. If your team already shares Beads, locate that workspace instead. You can also run the local setup yourself
before planning.

```bash
bd init --stealth --non-interactive --init-if-missing --skip-agents --skip-hooks
bd where --json
bd status --json
```

If the wrong workspace appears or Beads needs a migration, stop and check the project and `bd` version. Use a compatible
version or follow Beads' migration guidance after deciding to upgrade. Retry `plan` when the workspace is readable.

This request specifies a small change, its expected result and what must stay the same. The agent can investigate and
present the plan in one turn. If a request leaves the goal open, asks for exploration or involves consequential changes,
the agent waits for you to confirm the intent before research. You can also ask for that checkpoint.

Review how the plan proves success, preserves existing behavior and detects a likely failure. Here, support should see
the diagnostic only on request and scripts should still receive just `hello`. A test of stdout alone would pass even if
the program ignored the flag. The agent can run the original command before editing and repeat it afterward to verify
that existing scripts still work. Look for tests of both streams in both modes and README examples.

Say **Approve and implement** to record the accepted plan in Beads and start work immediately. Say **Approve** to record
it and stop. To continue later, use the task ID the agent returns, for example `Use implement for hello-demo-123`.
Inspect the task with `bd show <id> --json`, substituting your ID.

For one routine change you can ask to **plan and implement** in the initial request. The agent still checks the existing
behavior, records the plan and verifies the result. It pauses for a material change or a requested checkpoint. If you
also ask to review the plan before recording, expect the plan first. Approving it continues the requested delivery.

## Verify the result

The agent runs the project's checks, reviews the change and explains what you can try. Run these commands in the example
directory. The verbose invocation sends only the diagnostic stream to a temporary file.

```bash
python3 hello.py
diagnostics=$(mktemp)
python3 hello.py --verbose 2>"$diagnostics"
cat "$diagnostics"
rm "$diagnostics"
```

Expect two lines of `hello` followed by `running hello.py`. The last line comes from the diagnostic file. This shows
that scripts can keep reading the greeting. Whether the change saves support time takes feedback from actual use.

Review the files with `git status --short`. Committing is a separate decision. After an interruption,
[resume with the same task ID](../recovery.md).

## Other starting points

- **Start a project.** Ask `setup-project` to recommend a stack, for example for a Python CLI that filters an inventory
  file. Review its choices before scaffolding.
- **Review a plan.** Give `review-plan` a task or group ID for optional independent scrutiny.
- **Check existing behavior.** Ask `audit-project` to assess README usage. It can assess without Beads and reuse its
  evidence for an approved correction. See [audit guidance](../auditing.md).
- **Work on a group.** `implement` normally takes one ready task. Explicitly request `--all` to work through the group
  sequentially. A Git worktree is a separate checkout for isolating edits. Use
  [native worktrees](../recovery.md#worktrees) when isolation helps.

See [Skills and dependencies](../reference/skills.md) for the complete skill layout.
