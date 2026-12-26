# Python CLI recipe

Use this for an installable command-line application with a small Python codebase and no HTTP service requirement.
Preserve an existing Python toolchain when it is already coherent.

## Starting stack

For a greenfield project, prefer:

- `uv` for project creation, dependency management, environments, and locking;
- Typer for the CLI interface;
- pytest for behavioral tests;
- Ruff for linting and formatting.

Use current compatible releases selected by `uv`; do not copy version pins from this recipe.

A typical native start is:

```bash
uv init <project>
cd <project>
uv add typer
uv add --dev pytest ruff
```

Keep the application package under the layout produced by `uv` unless requirements justify another structure. Define a
normal project entry point so users run the installed command rather than a repository-only wrapper.

## Checks and smoke path

Use project-owned commands equivalent to:

```bash
uv run ruff check .
uv run ruff format --check .
uv run pytest
```

The smoke test should invoke the real CLI boundary, normally `--help` plus one harmless representative command, and
assert observable output/exit behavior rather than source text.

If local Git hooks are desired, use one existing hook mechanism or one small repository-owned mechanism that invokes the
same checks. Do not add multiple hook runners or a second task abstraction merely to wrap these commands.

## Documentation

Start with a README that covers installation, a first useful command, common configuration, and expected output. Add a
small architecture explanation only when component boundaries or important tradeoffs need it. CLI help is reference; it
does not replace task-oriented examples.

## Official references

- [uv projects](https://docs.astral.sh/uv/concepts/projects/init/)
- [Typer installation](https://typer.tiangolo.com/tutorial/install/)
- [pytest](https://docs.pytest.org/)
- [Ruff](https://docs.astral.sh/ruff/)
