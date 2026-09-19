# Repository tooling

The product is the `skills/` tree. Each installable skill is a directory containing `SKILL.md` and, when needed,
progressively disclosed `references/`, `scripts/`, or other supporting files.

`skills/dstack/` owns shared method/reference material. Task skills remain siblings so Agent Skills discovery finds them
independently. Do not nest task skills under `skills/dstack/` or recreate an installer that copies them into agent-owned
locations.

Current repository tooling is intentionally small:

- mdBook builds the maintainer/user documentation under `docs/`.
- `scripts/check-skill-layout.sh` validates the maintained multi-skill structure without freezing skill prose.
- hk coordinates formatting/linting and runs that structural skill check.
- rumdl checks Markdown.
- actionlint and YAML/TOML tooling check repository configuration.
- Beads is available for the maintainers' own tracked work.
- GitHub Actions also exercises discovery and installation through the pinned public Vercel `skills` CLI.

A future skill-local script is justified only when the operation is mechanical, repeated, and not already owned well by
a native tool. Prefer `bd`, `bd worktree`, Git, and project-owned commands over wrappers. Scripts must not become a
state layer or orchestration runtime.
