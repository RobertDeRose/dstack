"""Regenerate local reference for a release; this command writes to the checkout."""

from pathlib import Path

if __name__ == "__main__":
    target = Path(__file__).resolve().parents[1] / "docs/generated-reference.md"
    target.write_text("# Reference snapshot\n\nRun preview.py --help for current options.\n", encoding="utf-8")
