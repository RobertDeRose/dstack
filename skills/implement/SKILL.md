---
name: implement
description: "Deliver selected Beads work through verification, documentation, and review."
depends:
  - dstack
---

# Implement

Use or reuse [dstack](../dstack/SKILL.md). If missing, stop and give
`npx skills@latest add RobertDeRose/dstack --skill dstack --skill implement`.

## Select and claim

Select one task. For groups follow [native work](../dstack/references/native-work.md) before selection. Never claim a
coordination record. With `--all` process executable descendants in sequence.

Reuse current task, Git and readiness evidence. Otherwise refresh with `scripts/task-context ID --compact` and verify
continuation against current state and comments. Stop for completed, blocked or another actor's work. Resume your own
existing claim without claiming again. Only claim the exact authorized unassigned open task with `in_ready: true`.

Set `$s` to the installed scripts directory. Use `set -o pipefail` for both pipelines. If filtering is unavailable use
native JSON directly.

```bash
bd update "$id" --claim --json | "$s/task-context" "$id" --result claim
```

Verify ID, in-progress status, current actor and unchanged scope, design and acceptance before editing. Resolve
conflicts first. Reuse this claim and the selected task through close in uninterrupted work. For complex tasks or
missing fields consult [native work](../dstack/references/native-work.md) and fetch missing evidence.

## Deliver and verify

Stay in the entry files for routine work. Make the smallest change with regression tests and docs. Exercise the real
interface, replay preserved inputs and run agreed checks. Review the complete intended diff including new files. Fix
findings and verify corrections.

For substantial or high-risk changes demonstrate test sensitivity and use the [testing](../dstack/references/testing.md)
and [review](../dstack/references/review.md) guides. For substantial or conflicting guidance use
[documentation review](../dstack/references/documentation.md).

## Record and report

Keep incomplete or blocked work open with handoff evidence. Skip routine readback before close. Refresh ownership,
blockers and scope on interruption, lease expiry, possible concurrent writes, changed assumptions or any doubt about
freshness. Verify group integration before closing parents. Only for verified completion run

```bash
bd close "$id" --reason "$result_and_checks" --json | "$s/task-context" "$id" --result close
```

Verify ID, closed status and reason. Show how to try the result, expected outcome and remaining gaps. Suggest a commit
message from the reviewed diff. If authorized, stage only intended changes, honor hooks and refresh review and message
after material changes.
