# Development setup

The repository uses mise for maintainer tooling. There is no Python environment or package installation step.

```bash
git clone https://github.com/RobertDeRose/dstack.git
cd dstack
mise install
hk install
```

Run every repository check with:

```bash
hk check -a
```

See [Testing and validation](validation.md) for what it covers.

The repository pins Beads for maintainers who use dStack's own Beads workflow, but contributors do not need the
maintainer's task database to edit skills or documentation.

To exercise the skills without replacing an active global installation, use the Agent Skills CLI's project scope or an
isolated agent configuration. Evaluate the actual installed skill through the consuming agent rather than testing a
copied prose fragment.
