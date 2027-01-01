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

For a new request without a selected task, start with [plan](../plan/SKILL.md) and carry forward explicit delivery
authorization. If `plan` is unavailable, explain how to add it with
`npx skills@latest add RobertDeRose/dstack --skill plan` and resume the request. If an expected task is missing, locate
it before continuing.

Select one task. For groups follow [native work](../dstack/references/native-work.md) before selection. Never claim a
coordination record. With `--all` process executable descendants in sequence.

Reuse current task, Git and readiness evidence. On resume or without it, refresh with
`scripts/task-context ID --compact` and verify continuation against current state and comments. Stop for completed,
blocked or another actor's work. Resume your own existing claim without claiming again. Only claim the exact authorized
unassigned open task with `in_ready: true`.

Set `$s` to the installed scripts directory. Claim the task and read its current state in one step.

```bash
bd update "$id" --claim --quiet && "$s/task-context" "$id" --compact
```

Verify ID, in-progress status, current actor and unchanged scope, design and acceptance before editing. Resolve
conflicts first. Beads can grant a claim on a task that was just blocked. If `blocked` is true, report the blocker and
stop before editing. If the read fails, the claim may still have succeeded, so check the task before retrying. Reuse the
verified claim during delivery. Before continuing past `lease_expires_at`, run `bd heartbeat ID` to renew the claim. If
it fails, stop and recheck ownership. For complex tasks or missing fields consult
[native work](../dstack/references/native-work.md) and fetch missing evidence.

## Deliver and verify

Stay in the entry files for routine work. Exercise the agreed examples through the real interface. For a bug, reproduce
the failure first when feasible. Turn the examples into regression tests, make the smallest change and replay preserved
inputs. Run agreed checks. Update affected docs and follow the examples as a reader would. Review the complete intended
diff including new files. What could you remove while preserving the agreed behavior? Fix findings and verify
corrections.

For consequential state changes or checks, turn the planned counterexample into a regression through the consumer.
Before closing, run it with one representative input from the real caller, including the state it carries. If you use a
fixture, check it against the caller's output. Vary one input at a time with other requirements satisfied. Verify the
intended result and the absence of forbidden effects. If the evidence cannot distinguish the outcomes, revisit the
design or report the gap.

For consequential changes with tests that depend on shared resources or timing, repeat the affected suite under normal
concurrency. Investigate inconsistent results before claiming success.

For substantial or high-risk changes demonstrate test sensitivity and use the [testing](../dstack/references/testing.md)
and [review](../dstack/references/review.md) guides. For substantial or conflicting guidance use
[documentation review](../dstack/references/documentation.md).

## Record and report

Before closing, read `bd show "$id" --include-comments --json`. Check ownership, status, blockers and new comments.
Compare observed results with the current agreement. Verify group integration before closing parents. Keep incomplete
work open. For a handoff on your own task, append evidence and the next action with `bd note`.

Only for verified completion, use the revision from that review, preserving every digit and the sign. Use
`set -o pipefail`. If filtering is unavailable use native JSON directly.

```bash
bd close "$id" --if-revision="$revision" --reason "$result_and_checks" --json | "$s/task-context" "$id" --result close
```

Verify ID, closed status and reason. Show how to try the result, expected outcome and remaining gaps. Suggest a commit
message from the reviewed diff. If authorized, stage only intended changes, honor hooks and refresh review and message
after material changes.
