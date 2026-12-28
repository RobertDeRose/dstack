# Planning tools

For existing work read `bd show ID --include-comments --json`. Keep the original ID, history and reviewed revision.

## Check what changed during approval

While gathering evidence, run [check-changes](../scripts/check-changes) with the repository-relative files you rely on.
Include each relevant `--issue ID` and `--memory TERM` search. Keep the selection, workspace and returned `since`
reference to the private file. With `scripts` pointing to the installed scripts directory, run the first command before
reading the selected evidence and the second after approval, before any write.

```bash
"$scripts/check-changes" --save --workspace --memory timeout README.md src/config.py
"$scripts/check-changes" --since "$since"
```

Quote the exact reference, including the leading `@` and trailing digest. A successful comparison can report changes.
Reuse evidence only for unchanged inputs. Inspect changed files, tasks and decisions and check HEAD and status for Git
changes. Recheck uncovered assumptions. If a reference is missing or invalid, manually revalidate the original scope,
workspace and sources before writing. Never recapture a baseline after approval as proof of freshness.

If temporary storage is unavailable, omit `--save` and pass the returned JSON literally or via `--since -` on stdin.
Discard temporary evidence after the decision. Only durable Beads records support later continuation.

## Record authorized work

Record an approved plan or an explicitly requested routine change. Reuse the issue that owns the outcome. Preserve IDs,
history, earlier decisions and completed work. Create one issue with an ordered checklist for a bounded change. Split
only for independent outcomes, verification or real dependencies.

- `description` records the user, problem, accepted scope, outcome and behavior to preserve.
- `design` gives the approach, affected areas, sequence and any consequential alternative and deciding tradeoff.
- `acceptance` records the behavior examples, the failure to detect, required checks and documentation.
- `notes` or comments hold decisions, evidence locations, open questions, later observations and handoff context.

Choose `bug`, `feature`, `task` or `chore` for bounded work. Reserve `epic` for independently useful children. For a
short new plan with immediate delivery, create and read back in one shell call. Use the installed script path.

```bash
id=$(bd create "$title" --type "$type" --description "$problem" --design "$plan" \
  --acceptance "$checks" --notes "$notes" --silent) && printf '%s\n' "$id" && "$scripts/task-context" "$id"
```

For recording alone or without the helper use `bd create` with `--json` in place of `--silent` and read the result
directly. Before revising a plan, check the current issue, dependencies and discussion with
`bd show "$id" --include-comments --json` even if there was no pause. Reconcile changes first. Use
`bd update "$id" --if-revision="$revision" --json` with the reviewed revision and only approved field changes. Leave
unrelated decisions and notes intact. Use `--body-file` and `--design-file` for long text. Revisit material changes with
the user before writing.

Verify the returned ID, type, outcome, design, acceptance, notes and applicable relationships against the plan. Reuse
fresh readback for delivery. If evidence is missing or uncertain, inspect the selected issue before proceeding. Never
repeat a create just because readback failed.
