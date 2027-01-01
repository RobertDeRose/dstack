# Accepted interface decisions

## Timeout

Accepted September 10, 2026: reduce the default from 60 to 30 seconds to match the downstream client's connection
budget. `--timeout` remains an explicit override. This replaces the earlier 60-second convention, not the user's chosen
value.

## Machine-readable output

Accepted September 11, 2026: preserve exactly one JSON object on stdout, including with `--verbose`. Diagnostics must
use stderr because shell pipelines consume stdout as JSON. Do not remove this guarantee to accommodate a logging bug.
