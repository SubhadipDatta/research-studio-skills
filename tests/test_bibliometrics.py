import json
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path
from test_release import ROOT, module

bib = module("bibliometrics", "literature-review")
sample = ROOT/"examples"/"discovery"/"reports.json"
rows = json.loads(sample.read_text(encoding="utf-8"))


class Bibliometrics(unittest.TestCase):
    def test_counting_and_networks(self):
        r = bib.analyze(rows, [2021, 2022, 2023])
        self.assertEqual(r["networks"]["keywords"][0]["weight"], 2)
        self.assertEqual(len(r["networks"]["coupling"]), 2)
        self.assertEqual(len(r["networks"]["references"]), 2)
        self.assertEqual(r["multi_entity_reports"]["institutions"], 2)
        self.assertEqual(r["multi_entity_reports"]["affiliation_countries"], 2)
        self.assertAlmostEqual(sum(x["fractional"] for x in r["contributions"]["institutions"]), 4)
        self.assertEqual(r["unmapped_reports"], ["C", "D"])
        self.assertEqual(r["study_sites"]["features"][0]["geometry"]["coordinates"], [88, 22])
        self.assertEqual(r["median_slope_reports_per_year"], -0.5)
        self.assertEqual(r["annual"][2]["count"], 0)
        self.assertIsNone(r["annual"][3]["growth_pct"])

    def test_incomplete_and_ambiguous(self):
        r = bib.analyze(rows)
        self.assertIsNone(r["annual"][2]["count"])
        self.assertIsNone(r["median_slope_reports_per_year"])
        with self.assertRaises(ValueError):
            bib.analyze(rows+rows)
        with self.assertRaises(ValueError):
            bib.analyze([dict(rows[0], study_sites=[dict(name="Bad", lat=100, lon=0, locator="p1")])])
        with self.assertRaises(ValueError):
            bib.analyze(rows, max_pairs=1)

    def test_svg_exports(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp)/"report"
            subprocess.run([sys.executable, "-B", bib.__file__, str(sample),
                            "--output", str(dest)], check=True)
            self.assertEqual(len(list(dest.glob("*.svg"))), 8)
            for f in dest.glob("*.svg"):
                self.assertTrue(ET.parse(f).getroot().tag.endswith("svg"))
            self.assertEqual(len(json.loads((dest/"study-sites.geojson").read_text())["features"]), 2)
