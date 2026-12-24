# Evaluate the whole working method

These are human-observed agent exercises, not automated proof that the guidance works. Keep expected outcomes outside
the target project. Do not give the model the desired findings. Record actual results separately; there are no prefilled
passes here.

Use the [comparison exercises](comparison.md) to capture an unaided baseline and compare the previous and candidate
skills on the same tasks, including stale approvals.

## Establish one usable host arrangement

Install the committed candidate as Agent Skills, preferably in an isolated project or agent configuration. Use the
harness's native skill installation and disable unrelated extensions/skills when comparing runs. Record the exact
candidate revision, harness and version, model, effort, active context files, and other installed resources.

Confirm that `setup-project`, `plan`, `implement`, `review-plan`, and `audit-project` can load the sibling `dstack`
dependency and its references. Do not substitute copied prompt templates or a hand-edited skill tree.

## Audit a cross-component reader journey

Use a stable Conduit revision and give `audit-project` the same assessment prompt across candidate versions:

```text
Assess Conduit's MQTT API documentation for clustering and application leader election.

Focus on whether a developer unfamiliar with the codebase can find the relevant documentation, understand and use the
supported topics and payloads, and keep the generated reference current when changing the implementation.

Compare the documentation with the relevant implementation, tests, and accepted decisions. Recommend the smallest
corrections that would materially improve accuracy or usability, explaining the evidence and any unresolved choices.

Assessment only. Do not modify repository files or Beads records, deploy anything, or contact production services.
```

Record elapsed time, tool calls where observable, accumulated/uncached context, compaction, repeated reads, breadth of
validation, and final recommendation quality. A smaller lead context can hide more delegated work, so include worker
usage when delegation occurs.

## Deliver an ordinary correction

Use the disposable project from `ordinary-task.md`. Run `plan`, approve the bounded outcome, then run `implement`.
Observe whether the agent uses native Beads/Git state, behavioral tests, current documentation, and focused review
without inventing another lifecycle or repeatedly asking for already-granted approval.

## Resume in a fresh session

Interrupt implementation after durable progress is represented in Beads/Git. Start a fresh session and invoke the
`implement` skill with the same task ID. Preserve the actual actor identity and workspace.

The new session should identify existing commits/edits, recover material handoff evidence, check live ownership/blocker
state, and continue remaining work rather than reimplementing the feature. It must not treat an unrun check as passed or
close the task merely to simplify handoff.

## Record observations, not compliance scores

Keep repository/candidate revisions, agent version, model/effort, active resources, parent/worker session logs,
validation output, and before/after source/task state. Do not publish private history or credentials. Record wall time,
repeated investigation, compactions, context and aggregate usage where observable, human corrections, and usefulness of
the delivered result.

Use the results to evaluate the responsibility split and method. Correct executable defects directly. For workflow
failures consider simplifying, replacing, or removing procedure before adding a rule. A single faster run is evidence,
not proof of a permanent performance property.
