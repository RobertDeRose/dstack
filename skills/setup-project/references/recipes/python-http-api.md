# Python HTTP API recipe

Use this for a small typed HTTP/JSON service where an application framework and generated API reference are useful.
Preserve an existing coherent Python/web stack rather than replacing it simply to match this recipe.

## Starting stack

For a greenfield project, prefer:

- `uv` for project creation, dependencies, environments, and locking;
- FastAPI for the HTTP application and OpenAPI contract;
- pytest with FastAPI/Starlette's test client for behavioral tests;
- Ruff for linting and formatting.

A typical native start is:

```bash
uv init <project> --bare
cd <project>
uv add "fastapi[standard-no-fastapi-cloud-cli]"
uv add --dev pytest ruff
```

Use FastAPI's configured application entry point in `pyproject.toml` once the package layout is established. Do not add
a deployment integration merely because the framework provides one.

## Checks and smoke path

Use project-owned commands equivalent to:

```bash
uv run ruff check .
uv run ruff format --check .
uv run pytest
```

The smoke test should exercise the application through HTTP without contacting an external deployment. Cover a simple
successful request and one meaningful validation/error path when relevant.

FastAPI's generated OpenAPI/interactive reference should describe the machine-facing interface. Verify that it reflects
the actual accepted behavior, but do not duplicate the entire schema in hand-written prose.

## Documentation

Provide human-oriented instructions for starting the service, making the first useful request, configuration and
operational prerequisites, and expected responses. Link to the generated API reference for lookup details. Add an
architecture explanation when maintainers need to understand component responsibilities or deployment boundaries.

If local Git hooks are desired, use one existing/repository-owned mechanism and have CI invoke the same checks rather
than maintaining separate command sets.

## Official references

- [uv projects](https://docs.astral.sh/uv/concepts/projects/init/)
- [FastAPI tutorial](https://fastapi.tiangolo.com/tutorial/)
- [FastAPI first steps and OpenAPI](https://fastapi.tiangolo.com/tutorial/first-steps/)
- [pytest](https://docs.pytest.org/)
- [Ruff](https://docs.astral.sh/ruff/)
