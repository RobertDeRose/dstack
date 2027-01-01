# Beads records

New dStack work uses ordinary Beads records. No dStack labels, feature slugs, metadata keys, step types, or note grammar
are required. A small change is usually one task; an epic and children are useful when outcomes need decomposition.
Native dependency relationships represent real ordering and blockers, not a mandatory five-stage process.

Use descriptions for scope/context, design notes when an approach needs recording, acceptance criteria for observable
outcomes, and comments/notes for decisions, findings, verification boundaries, and a concise resume point. A long task
title does not have to become a commit subject. Commit messages follow repository conventions and the actual reviewed
diff.

Beads memories can preserve relevant reusable lessons with the user's approval. Memory is not live task state or an
instruction to override newer evidence and accepted decisions. Link durable rationale rather than copying whole
histories.

Older `workflow:feature`, `feature:*`, `dstack:step:*`, `dstack:work:implementation`, and `dstack.base_branch` values
can remain in historical records. They do not activate tracking or cause automatic migration. See
[Compatibility](compatibility.md).
