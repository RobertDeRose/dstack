---
name: plan
description: "Turn a request into an approved, verifiable plan in Beads and hand off authorized work."
depends:
  - dstack
---

# Plan

Ask for the request if missing.

## Step 1 — Confirm intent

Read [dstack](../dstack/SKILL.md) first. If missing, stop and give
`npx skills@latest add RobertDeRose/dstack --skill dstack --skill plan`. Use **Choose the depth** on the request before
investigating the project or inferring authorization.

Identify user, problem, result, scope and constraints. For consequential, ambiguous or exploratory work, or when asked
to confirm intent, restate the goal and wait for confirmation before research, even if asked to implement. Ask only
material questions. Confirm corrections. A routine request can confirm intent on its own. Honor requested checkpoints at
the stage named.

## Step 2 — Check the workspace

After confirmation, run `scripts/preflight --plan` from the shared skill and search for relevant source in one exchange.
For one routine task use these two files only. Defer `implement` until delivery is authorized.

## Step 3 — Gather the planning context

Use [preflight](../dstack/scripts/preflight)'s Git status and native issue count. Inspect relevant tasks unless the
count is zero. On preflight failure use [workspace guidance](../dstack/references/native-work.md#locate-the-workspace).
Never repair or install here.

If a plan decision is needed, run `scripts/check-changes --save --workspace [--issue ID] [--memory TERM] FILE...` before
the reads supporting your plan. Give files relative to the repository root. Match the workspace and retain the `since`
reference and selected inputs. `missing` lists files that don't exist. Unless the plan creates them, correct the path
and capture again. Without temporary storage omit `--save` and keep inline JSON, where a missing file is `null`. Batch
independent reads. If the selection expands, refresh the baseline and verify earlier findings.

Probe the user path, cause and compatibility. If solved, show how and stop unless asked for follow-up. Pause for
confirmation on material changes to intent, scope or risk, including routine work becoming consequential. For existing
or consequential work follow
[planning tools](../dstack/references/planning-tools.md).

## Step 4 — Review the plan

Show the gap and the smallest approach that fits the behavior examples. Use the examples as acceptance checks, including
the failure to catch and any instructions a reader will need. Lead consequential proposals with the shared comparison.
For consequential state checks or changes, make the counterexample a concrete acceptance check. State what changes, what
stays the same and the observation that distinguishes the outcomes.

For proposal only, respect the format and stop. Proceed directly only for routine work with explicit delivery
authorization, unchanged scope and no requested review.

For all other work, present the plan. Offer approval, approval and implementation, or revisions. Wait for the decision
before recording or editing. Reconfirm material revisions.

## Step 5 — Record approved work

If you paused for approval, inspect `scripts/check-changes --since 'REFERENCE'` before writing. Check differences even
on exit 0. `issue_ids` lists tasks added or deleted since. Read each one and reuse a task that already owns this
outcome. If the helper is unavailable, recheck manually, including a search for such a task. Discard the reference after
use. Stop on workspace mismatch. Seek renewed approval for uncertainty or material changes to scope, approach,
acceptance or risk.

For a new routine task use `bug`, `feature`, `task` or `chore`. Set `$s` to the installed scripts directory and run

```bash
id=$(bd create "$title" --type "$type" --description "$outcome" --design "$steps" --acceptance "$checks" --silent) &&
  echo "$id" && "$s/task-context" "$id" --compact
```

Verify ID, type, scope, design, acceptance and any notes or relationships against the plan. For incomplete or unexpected
results use the full planning guidance. Give the ID and `bd show <id> --json`. Without delivery authorization stop here.
Prior authorization for unchanged routine work still applies after the requested review unless withdrawn. With
authorization continue through sibling `implement` with this evidence. If missing, explain how to install `dstack` and
`implement` together and resume.
