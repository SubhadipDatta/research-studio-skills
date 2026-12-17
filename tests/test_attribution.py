"""Test the shipped notices, mappings and source records, including failure cases."""
import csv
from pathlib import Path
import re
import shutil
import tempfile
import unittest
from unittest.mock import patch

from test_release import install, module

credits = module("credits")
ROOT = install.ROOT


class Attribution(unittest.TestCase):
    def test_catalog_credits_are_current_and_portable(self):
        rendered = dict(credits.render())
        expected = {p.parent/"references"/"credits.md" for p in (ROOT/"skills").glob("*/SKILL.md")}
        self.assertEqual(set(rendered), expected)
        for path, body in rendered.items():
            self.assertEqual(path.read_text(encoding="utf8"), body, path)
            for href in re.findall(r"\]\(([^)]+)\)", body):
                self.assertTrue(href.startswith("https://") or href == "../LICENSE", href)

    def test_credits_and_license_cannot_silently_disappear(self):
        with tempfile.TemporaryDirectory() as d:
            folder = Path(d)/"skills"
            shutil.copytree(install.SOURCE, folder)
            license_file = folder/"decision-analysis"/"LICENSE"
            with patch.object(install, "SOURCE", folder):
                license_file.write_text("changed")
                with self.assertRaisesRegex(ValueError, "License mismatch"):
                    install.validate()
                shutil.copyfile(ROOT/"LICENSE", license_file)
                (license_file.parent/"references"/"credits.md").write_text("")
                with self.assertRaisesRegex(ValueError, "Missing attribution"):
                    install.validate()

    def test_export_blocks_stale_credits_before_writing(self):
        with tempfile.TemporaryDirectory() as d:
            source = Path(d)/"skills"
            shutil.copytree(install.SOURCE, source)
            page = source/"decision-analysis/references/credits.md"
            text = page.read_text(encoding="utf8").replace("CC BY-NC-SA 4.0", "MIT")
            page.write_text(text, encoding="utf8")
            with patch.object(install, "SOURCE", source):
                with self.assertRaisesRegex(ValueError, "Stale attribution"):
                    install.export(Path(d)/"dist")
            self.assertFalse((Path(d)/"dist").exists())

    def test_register_coverage_and_evidence(self):
        with (ROOT/"docs/source-register.csv").open(encoding="utf8", newline="") as f:
            rows = list(csv.DictReader(f))
        index = (ROOT/"docs/SOURCES.md").read_text(encoding="utf8")
        ids = [r["blob"] for r in rows]
        self.assertEqual(len(ids), len(set(ids)))
        linked = re.findall(r"SKILL\.md\)[^\n`]*`([a-f0-9]{40})`", index)
        self.assertCountEqual(linked, [r["blob"] for r in rows for _ in r["skills"].split()])
        self.assertEqual(len(rows), 70)
        self.assertEqual(len({r["project"] for r in rows}), 29)
        for r in rows:
            self.assertTrue(all(v.strip() for v in r.values()))
            self.assertIn(r["source"], index)
            self.assertIn(r["license_url"], index)
            self.assertRegex(r["license_blob"], r"^[a-f0-9]{40}$")
            for name in r["skills"].split():
                page = (ROOT/"skills"/name/"references/credits.md").read_text(encoding="utf8")
                for field in ("file_terms", "project_terms", "source", "blob", "topic", "caution"):
                    self.assertIn(r[field], page)
        restricted = [r for r in rows if "NC-SA" in r["project_terms"]]
        self.assertCountEqual([r["skills"] for r in restricted], ["market-research", "decision-analysis"])
        for r in restricted:
            self.assertEqual(r["use"], "Design reference")
            self.assertIn("No import", r["caution"])

    def test_all_external_markdown_links_indexed(self):
        def urls(path):
            return set(re.findall(r"\]\((https?://[^)]+)\)", path.read_text(encoding="utf8")))
        index = urls(ROOT/"docs/SOURCES.md")
        files = list(ROOT.glob("*.md"))
        for folder in ("docs", "integrations", "skills"):
            files.extend((ROOT/folder).rglob("*.md"))
        for path in files:
            self.assertFalse(urls(path)-index, (path, urls(path)-index))
