# Security

Agent Skills are instructions and local files, not an authorization boundary or sandbox. The host agent and any commands
it executes use the invoking user's permissions. Review skill sources before installing third-party updates.

dStack does not install external tools during skill installation. Tracked workflows require Beads; if `bd` is missing,
the skill should stop and tell the user rather than silently installing or upgrading it. Target-project dependencies,
deployments, publishing, production access, commits, pushes, and destructive Git actions remain subject to explicit user
scope.

The current installable skills ship no executable helper scripts. The repository-level
`scripts/check-skill-layout.sh` is maintainer validation and is not part of an installed skill. If future skills add
`scripts/`, treat those files as executable code: keep them narrow, document prerequisites, avoid global-environment
mutation when possible, and require normal authorization for installation or external effects.

Use public `bd` commands for Beads state rather than reading or mutating `.beads` storage directly. Do not publish
internal task comments or decisions without reviewing their contents and destination access controls.
