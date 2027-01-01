# Local preview

Local preview prints a request description for people preparing a client integration. It does not connect to a server.

## First preview

You need Python 3.12 or newer. Run these commands from this directory; no packages need installing:

```bash
cp sample.json config.json
python -B preview.py
```

The result is `{"name": "example", "timeout": 30}`. Your local `config.json` is an object with a string `name` field;
edit that field to preview a different client. The sample file is safe to copy and contains no credentials.

## Change the timeout

Pass `--timeout 15` to override the timeout. It is measured in seconds, must be positive, and defaults to 30 seconds.
Use `--config sample.json` to read a different file instead of `config.json`. Missing or invalid configuration prints an
error on stderr and exits with status 2; copy the sample or supply a valid path and retry.

## Diagnose a preview

Add `--verbose` to print diagnostics on stderr. Stdout remains one JSON object so another program can parse it.
`python -B preview.py --help` lists the options without reading configuration.

## Development

Run `python -B -m unittest discover -s tests -p check_preview.py -q` from this directory. It tests the basic preview and
local Markdown links without creating configuration or generating documentation. To undo the tutorial setup, delete only
the local copy `config.json` that you created.

See [architecture](docs/architecture.md), [accepted decisions](docs/decisions.md), and
[documentation maintenance](docs/maintenance.md) for responsibilities, rationale, and optional reference generation.
