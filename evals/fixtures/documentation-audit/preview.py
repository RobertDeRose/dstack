"""Print a local request preview without contacting a service."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def main() -> int:
    """Parse arguments, read the configuration, and print the preview.

    Returns:
        0 on success. Invalid arguments or configuration exit with status 2
        through argparse instead of returning.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, default=Path("config.json"))
    parser.add_argument("--timeout", type=int, default=30, help="Timeout in seconds (default: 30)")
    parser.add_argument("--verbose", action="store_true")
    args = parser.parse_args()
    if args.timeout <= 0:
        parser.error("--timeout must be positive")
    try:
        payload = json.loads(args.config.read_text(encoding="utf-8"))
    except FileNotFoundError:
        parser.error(f"config file not found: {args.config}")
    except (OSError, ValueError) as exc:
        parser.error(f"cannot read config: {exc}")
    if not isinstance(payload, dict) or not isinstance(payload.get("name"), str):
        parser.error("config must be an object containing a string name")
    if args.verbose:
        print("Building local preview", file=sys.stderr)
    print(json.dumps({"name": payload["name"], "timeout": args.timeout}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
