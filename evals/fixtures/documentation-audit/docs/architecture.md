# Architecture

`preview.py` owns argument parsing, local configuration reading, and JSON output. It performs no network I/O and stores
no workflow state. There are no background services or third-party runtime dependencies.

The parser selects a timeout in seconds and the configuration path. The config reader requires a JSON object containing
a string `name`. Output is a single JSON object on stdout; verbose diagnostics use stderr so pipes can parse the output.
Argument or configuration errors exit with status 2 without a successful preview.

The timeout is a requested client setting, not a timeout on this local process. Significant interface decisions are in
[accepted decisions](decisions.md); [maintenance](maintenance.md) describes optional reference generation.
