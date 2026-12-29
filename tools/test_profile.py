"""Verify the public profile without requesting images from external services."""

import re
import unittest
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = "https://raw.githubusercontent.com/PoloTheFirst/PoloTheFirst/output/"


class ProfileTests(unittest.TestCase):
    def test_generated_block(self) -> None:
        readme = (ROOT / "README.md").read_text()
        workflow = (ROOT / ".github/workflows/main.yml").read_text()
        self.assertIn("target_branch: output", workflow)
        self.assertIn("pacman", workflow)
        stem = OUTPUT + "pacman-contribution-graph"
        self.assertEqual(readme.count(stem + "-dark.svg"), 1)
        self.assertEqual(readme.count(stem + ".svg"), 2)

    def test_profile_links(self) -> None:
        readme = (ROOT / "README.md").read_text()
        self.assertNotRegex(readme, r"(?i)file:|/home/|/Users/|localhost|127\.0\.0\.1")
        sources = re.findall(r'\bsrc(?:set)?="([^"]+)"', readme)
        self.assertIn("assets/2_PC-A.png", sources)
        self.assertIn("docs/ui/polothefirst.svg", sources)
        for kind in ("version", "feature", "platform"):
            self.assertEqual(sources.count(f"docs/badges/{kind}.svg"), 2)
        for src in sources:
            with self.subTest(src=src):
                if urlsplit(src).scheme:
                    self.assertTrue(src.startswith((OUTPUT, "https://img.shields.io/badge/")))
                else:
                    path = ROOT / src
                    self.assertTrue(path.resolve().is_relative_to(ROOT))
                    self.assertTrue(path.is_file())
                    if path.suffix == ".svg":
                        self.assertIn("<svg", path.read_text())
