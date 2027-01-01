# Security

Agent Skills are instructions and local files, not an authorization boundary or sandbox. The host agent and any commands
it executes use the invoking user's permissions. Review skill sources before installing third-party updates.

dStack does not install external tools during skill installation. Tracked workflows require Beads; if `bd` is missing,
the skill should stop and tell the user rather than silently installing or upgrading it. Target-project dependencies,
deployments, publishing, production access, commits, pushes, and destructive Git actions remain subject to explicit user
scope.

Review the installed [Python helpers](../reference/skills.md#read-only-helpers) as executable code. They call local Git
and Beads commands with the user's permissions. They do not initialize tracking, claim tasks or write changes. Keep
comparison inputs private. They include local paths, task IDs and search terms. Pass JSON as data without shell
evaluation. A successful read grants no authorization to modify the repository or tracking.

Use public `bd` commands for Beads state rather than reading or mutating `.beads` storage directly. Do not publish
internal task comments or decisions without reviewing their contents and destination access controls.
