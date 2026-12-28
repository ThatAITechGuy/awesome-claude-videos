#!/usr/bin/env python3
"""Unit tests for catalog integrity, deduplication, README synchronization, and rubric presence."""

import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import verify_catalog as vc


class TestAwesomeCatalog(unittest.TestCase):
    def test_catalog_schema_and_dedup(self) -> None:
        catalog = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
        errors = vc.validate_schema(catalog)
        self.assertEqual(errors, [], f"Schema errors: {errors}")

    def test_readme_contains_every_catalog_entry(self) -> None:
        catalog = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
        errors = vc.check_readme_sync(catalog)
        self.assertEqual(errors, [], f"README sync errors: {errors}")

    def test_required_repo_files_exist(self) -> None:
        for rel in ["README.md", "catalog.json", "QUALITY_RUBRIC.md", "CONTRIBUTING.md", "LICENSE", "docs/index.html"]:
            self.assertTrue((ROOT / rel).exists(), f"Missing required file: {rel}")

    def test_no_local_home_path_leaks(self) -> None:
        for path in [ROOT / "README.md", ROOT / "catalog.json", ROOT / "QUALITY_RUBRIC.md", ROOT / "docs/index.html"]:
            text = path.read_text(encoding="utf-8")
            self.assertNotIn("/Users/", text, f"Local macOS home path leaked in {path.name}")
            self.assertNotIn("C:\\Users\\", text, f"Local Windows home path leaked in {path.name}")


if __name__ == "__main__":
    unittest.main()
