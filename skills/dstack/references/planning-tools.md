# Planning tools

## Check what changed during approval

While gathering evidence, run [check-changes](../scripts/check-changes) with the repository-relative files you rely on.
Include each relevant `--issue ID` and `--memory TERM` search. Keep the compact JSON in context. For example, with
`scripts` pointing to the installed dstack scripts directory, run the first command before presenting the plan and the
second after approval, before any write.

```bash
"$scripts/check-changes" --memory timeout README.md src/config.py
"$scripts/check-changes" --since "$previous_json"
```

Pass the original JSON literally or via `--since -` on stdin. With `{"changed":{}}`, reuse the evidence. Otherwise
inspect the named changes, including Git status and HEAD for a Git change. Decide whether the plan still holds. Check
any uncovered assumptions directly. Without a baseline, recheck the relevant sources and Git and Beads state manually.
Never take the initial snapshot after approval as proof that the plan is current.

## Create durable work only after plan approval

Reuse the issue that owns the outcome. Preserve IDs, history, earlier decisions and completed work. Create one issue
with an ordered checklist for a bounded change. Split only for independent outcomes, verification or real dependencies.

- `description` records the user, problem, accepted scope, outcome and behavior to preserve.
- `design` gives the approach, affected areas, sequence and any consequential alternative and deciding tradeoff.
- `acceptance` states observable success, the failure to detect, required checks and documentation.
- `notes` or comments hold decisions, evidence locations, open questions, later observations and handoff context.

Choose `bug`, `feature`, `task` or `chore` for bounded work. Reserve `epic` for independently useful children. For a
short new plan with immediate delivery, create and read back in one shell call. Use the installed script path.

```bash
id=$(bd create "$title" --type "$type" --description "$problem" --design "$plan" \
  --acceptance "$checks" --notes "$notes" --silent) && printf '%s\n' "$id" && "$scripts/task-context" "$id"
```

For recording alone or without the helper use `bd create` with `--json` in place of `--silent` and read the result
directly. For revisions use `bd update "$id"` with only approved field changes and `--json`. Preserve earlier notes with
`--append-notes`. Use `--body-file` and `--design-file` for long text. Consult installed help for version-specific
options.

Verify the returned ID, type, outcome, design, acceptance, notes and applicable relationships against the plan. Reuse
fresh readback for delivery. If evidence is missing or uncertain, inspect the selected issue before proceeding. Never
repeat a create just because readback failed.
