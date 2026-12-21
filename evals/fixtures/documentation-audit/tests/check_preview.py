"""Check the preview command and the fixture's local documentation links."""

from __future__ import annotations

import json
import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class PreviewTests(unittest.TestCase):
    """Tests that run the preview command and resolve local Markdown links."""

    def test_default_with_explicit_configuration(self) -> None:
        result = subprocess.run(
            [sys.executable, "-B", "preview.py", "--config", "sample.json"],
            cwd=ROOT,
            capture_output=True,
            text=True,
            timeout=10,
            check=True,
        )
        self.assertEqual(json.loads(result.stdout), {"name": "example", "timeout": 30})

    def test_local_documentation_links(self) -> None:
        for page in [ROOT / "README.md", *sorted((ROOT / "docs").glob("*.md"))]:
            text = page.read_text(encoding="utf-8")
            self.assertTrue(text.strip(), page)
            for target in re.findall(r"\[[^\]]+\]\(([^)]+)\)", text):
                self.assertTrue((page.parent / target).is_file(), (page, target))


if __name__ == "__main__":
    unittest.main()
