# Beads-native control plane

> Historical design: this record describes the earlier fixed feature workflow, not the current ordinary-task skills. See
> [current architecture](../../architecture/index.md).

## Overview

The Beads-native control plane made Beads the durable source of dStack workflow state while Git remains responsible for
repository content and history. dStack reads those systems directly for deterministic workflow operations instead of
maintaining a separate state model.

The feature established an earlier form of the responsibility split retained by current dStack: Beads tracks work and
relationships, Git tracks repository state, and skills make semantic decisions. The former dStack CLI mechanics were
later removed in favor of native tools.

## User Impact

Feature progress, task ownership, dependencies, approval gates, and completion are represented directly in Beads.
Interrupted repository work remains visible through Git, so a later session can resume existing tasks and worktrees
instead of reconstructing them from dStack-specific recovery data.

The historical workflow made repository setup separate from tracked feature work. Current dStack keeps that separation
without the fixed feature lifecycle described below.

## Implemented Design

{{#include design.md}}
