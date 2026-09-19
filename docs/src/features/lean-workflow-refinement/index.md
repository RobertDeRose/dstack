# Lean workflow and documentation lifecycle

> Historical design: this record describes the earlier fixed feature workflow, not the current ordinary-task skills. See
> [current architecture](../../architecture/index.md).

## Overview

This historical feature established an earlier fixed lifecycle: plan the requested change, review it against the
repository, obtain human approval, implement bounded tasks, and close the completed feature. Current dStack no longer
requires that lifecycle; this page preserves the design record that led to later simplification.

The feature also defined historical publication rules such as canonical task commits, persistent close blockers, and
close-owned documentation finalization. Those rules are not part of the current ordinary-task skill workflow.

## User Impact

Users get a predictable path from an initial request to a reviewed and documented implementation. Planning captures
intent before broad repository investigation, review turns the accepted direction into implementation tasks, and
implementation can safely resume or correct unpublished task commits without creating parallel workflow state.

Close reviews the complete delivered feature before publishing documentation. New or changed feature documentation
receives one close-owned documentation commit, while valid documentation already inherited unchanged from the base is
accepted without an empty replacement commit. Target repositories continue to own their own tests, builds, linters, and
other project-specific validation.

## Implemented Design

{{#include design.md}}
