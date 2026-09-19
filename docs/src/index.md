# dStack

![dStack logo](assets/img/dstack_logo.png#center)

dStack is a set of portable Agent Skills for project setup, planning, implementation, plan review, and project
auditing. It gives coding agents a repeatable engineering method while leaving durable state and repository mechanics
with the tools that already own them.

Beads owns tracked work and decisions. Git owns repository state. Target projects own validation and documentation. The
host agent owns execution and context isolation. dStack adds no workflow database, runtime orchestrator, required
feature lifecycle, document schema, or task-to-commit mapping.

The shared `dstack` skill provides the common method and progressive-disclosure references. The `setup-project`,
`plan`, `implement`, `review-plan`, and `audit-project` skills depend on it and stay focused on their own outcome.

Start with [Getting Started](getting-started/index.md). For the responsibility split see
[Architecture](architecture/index.md); for earlier installations see [Compatibility](reference/compatibility.md).
