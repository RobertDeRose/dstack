---
name: plan
description: "Turn a request into an approved, verifiable plan in Beads and hand off authorized work."
depends:
  - dstack
---

# Plan

Ask for the request if missing.

## Step 1 — Confirm intent

Identify user, problem, result, scope and constraints. A clear, local, low-risk request confirms intent. For ambiguous,
exploratory or consequential work, or a requested checkpoint, restate the goal and wait for confirmation before
research. Ask only material questions. Confirm corrections.

## Step 2 — Load the shared workflow

After confirmation, load [dstack](../dstack/SKILL.md), run `scripts/preflight --plan` from that skill and search for the
relevant source in one exchange. If the shared skill is missing, stop and give
`npx skills@latest add RobertDeRose/dstack --skill dstack --skill plan`. For one routine task use these two files only.
Defer `implement` until delivery is authorized.

## Step 3 — Gather the planning context

Use [preflight](../dstack/scripts/preflight)'s Git status and native issue count. Inspect relevant tasks unless the
count is zero. On preflight failure use [workspace guidance](../dstack/references/native-work.md#locate-the-workspace).
Never repair or install here.

For work needing approval, run `scripts/check-changes --save --workspace [--issue ID] [--memory TERM] FILE...` before
the reads supporting your plan. Match the workspace and retain the `since` reference and selected inputs. Without
temporary storage omit `--save` and keep inline JSON. Batch independent reads. If the selection expands, refresh the
baseline and verify earlier findings.

Probe the user path, cause and compatibility. If solved, show how and stop unless asked for follow-up. Pause for
confirmation on material changes to intent, scope or risk, including routine work becoming consequential. For existing
or consequential work follow
[planning tools](../dstack/references/planning-tools.md).

## Step 4 — Review the plan

Give a short checklist covering the gap, approach, observable success, compatibility examples, failure to catch and
documentation. Lead consequential proposals with the shared comparison. For proposal only, respect the format and stop.
Otherwise ask for approval, approval and implementation, or revisions. Wait. Reconfirm revisions.

## Step 5 — Record approved work

After approval inspect `scripts/check-changes --since 'REFERENCE'` before any write. Empty changes confirm the selected
evidence. Inspect differences even on exit 0. If unavailable, recheck manually and seek renewed approval on uncertainty.
Discard after use. Stop on workspace mismatch. Seek renewed approval for material changes to scope, approach, acceptance
or risk. For one new routine task use type `bug`, `feature`, `task` or `chore`. Set `$s` to the installed scripts
directory and run

```bash
id=$(bd create "$title" --type "$type" --description "$outcome" --design "$steps" --acceptance "$checks" --silent) &&
  echo "$id" && "$s/task-context" "$id" --compact
```

Verify ID, type, scope, design, acceptance and any notes or relationships against the plan. For incomplete or unexpected
results use the full planning guidance. Give the ID and `bd show <id> --json`. Plain approval ends here. With explicit
delivery authorization continue through sibling `implement` with this evidence. If missing, explain how to install
`dstack` and `implement` together and resume.
