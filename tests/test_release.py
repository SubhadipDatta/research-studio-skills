"""Offline release checks. All files and observations used here are synthetic."""
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import re
import tempfile
import unittest
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]


def module(name, folder=None):
    base = ROOT/"skills"/folder/"scripts" if folder else ROOT/"tools"
    spec = spec_from_file_location(name, base/(name+".py"))
    mod = module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


install = module("install")
ledger = module("ledger", "research-discovery")
screen = module("screen", "research-discovery")
pixels = module("pixels", "geospatial-intelligence")
inventory = module("inventory", "document-intelligence")


class Release(unittest.TestCase):
    def test_skills(self):
        self.assertTrue(install.validate())
        for f in (ROOT/"skills").glob("*/SKILL.md"):
            s = f.read_text(encoding="utf-8")
            for marker in ("Plan", "Build", "Working with other skills"):
                self.assertIn(marker, s)
            for peer in re.findall(r"^## Working with other skills\n(.+)", s, re.M | re.S):
                for target in re.findall(r"\x60([a-z-]+)\x60", peer):
                    self.assertTrue((ROOT/"skills"/target/"SKILL.md").is_file(), target)

    def test_local_links(self):
        for f in ROOT.rglob("*.md"):
            if any(p.startswith(".") for p in f.relative_to(ROOT).parts):
                continue
            for dest in re.findall(r"\]\(([^)]+)\)", f.read_text(encoding="utf-8")):
                if "://" not in dest:
                    self.assertTrue((f.parent/dest.split("#")[0]).exists(), (f.name, dest))

    def test_install_check_and_protection(self):
        with tempfile.TemporaryDirectory() as d:
            parent = Path(d)/"skills"
            with self.assertRaises(FileNotFoundError):
                install.install(parent, check=True)
            target = install.install(parent)
            self.assertEqual(target, install.install(parent))
            self.assertEqual(target, install.install(parent, check=True))
            user = target/"local.md"
            user.write_text("keep")
            with self.assertRaises(FileExistsError):
                install.install(parent)
            self.assertEqual(user.read_text(), "keep")

    def test_duplicate(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d)/"skills"/"code-review"
            path.mkdir(parents=True)
            (path/"SKILL.md").write_text("existing")
            with self.assertRaises(FileExistsError):
                install.install(path.parent)

    def test_archives(self):
        with tempfile.TemporaryDirectory() as d:
            install.export(Path(d))
            archives = list(Path(d).glob("*.zip"))
            self.assertEqual(len(archives), 25)
            for f in archives:
                with ZipFile(f) as z:
                    self.assertIsNone(z.testzip())
                    self.assertEqual(len(z.namelist()), len(set(z.namelist())))
                    self.assertIn(f.stem+"/references/credits.md", z.namelist())
                    self.assertIn(f.stem+"/SKILL.md", z.namelist())
                    self.assertEqual(z.read(f.stem+"/LICENSE"), (ROOT/"LICENSE").read_bytes())
                    for name in z.namelist():
                        if name == f.stem+"/LICENSE":
                            continue
                        self.assertEqual(z.read(name), (ROOT/"skills"/name).read_bytes())


class Literature(unittest.TestCase):
    def setUp(self):
        self.h = dict(title="Pond cooling", year=2024, doi="https://doi.org/10.1234/XYZ",
                      relevant=True, peer=True, peer_proof="article-p1")

    def test_merge_and_refresh(self):
        old = ledger.merge([self.h, dict(self.h, doi="doi:10.1234/xyz", page=2)], "2025-01-01")
        self.assertEqual(len(old["records"]), 1)
        new = ledger.merge([dict(self.h, year=2025), dict(self.h, doi="10.1234/new")],
                           "2025-03-01", old)
        self.assertEqual(new["new"], ["R000002"])
        self.assertEqual(new["changed"], ["R000001"])
        self.assertEqual(len(new["records"][0]["history"]), 3)
        self.assertEqual(len(old["records"][0]["history"]), 2)
        self.assertEqual(new["review_groups"], [["R000001", "R000002"]])

    def test_only_exact_identity(self):
        h = dict(self.h, doi=None, url="https://example.org/a")
        r = ledger.merge([h, h, dict(h, url="https://example.org/b")], "2026-01-01")
        self.assertEqual(len(r["records"]), 2)
        self.assertTrue(r["review_groups"])
        self.assertEqual(ledger.doi_key("https://doi.org/10.1234/ABC(1)"), "10.1234/abc(1)")

    def test_bad_refresh(self):
        with self.assertRaises(ValueError):
            ledger.merge([{}], "2026-01-01")
        with self.assertRaises(ValueError):
            ledger.merge([], "2025-01-01", ledger.merge([], "2026-01-01"))

    def test_years(self):
        years = screen.parse_years("2018,2020-2024,2026")
        self.assertEqual(len(years), 7)
        self.assertEqual(screen.decide(self.h, years, "peer")["decision"], "candidate")
        self.assertEqual(screen.decide(dict(self.h, year=None), years, "peer")["decision"], "pending")
        self.assertEqual(screen.decide(dict(self.h, year=2025), years, "peer")["decision"], "exclude")
        with self.assertRaises(ValueError):
            screen.parse_years("2024-2021")

    def test_evidence_independence(self):
        for mode, expected in [("both", "pending"), ("peer", "candidate"),
                               ("scopus", "pending"), ("either", "candidate")]:
            self.assertEqual(screen.decide(dict(self.h, scopus=True), None, mode)["decision"], expected)
        h = dict(self.h, scopus=True, scopus_proof="record-A")
        self.assertEqual(screen.decide(h, None, "both")["decision"], "candidate")
        self.assertEqual(screen.decide(dict(h, peer=False), None, "both")["decision"], "exclude")
        self.assertEqual(screen.decide(dict(h, retracted=True), None, "any")["decision"], "exclude")
        self.assertEqual(screen.decide(dict(h, relevant=None), None, "any")["decision"], "pending")

    def test_pagination(self):
        q = dict(id="Q1", executed_at="2026-01-01", engine="synthetic", query="pond",
                 pages=[dict(cursor="p1", ids=["a"], next="p2"),
                        dict(cursor="p2", ids=["b"], next=None)], stop="exhausted")
        def problems():
            return screen.coverage({"queries": [q]})[0]["problems"]
        self.assertEqual(problems(), [])
        q["pages"][1].update(cursor="p3", ids=["a"])
        self.assertEqual(problems(), ["gap", "repeat"])
        q.update(pages=[], stop="blocked")
        self.assertIn("incomplete", problems())


class Spatial(unittest.TestCase):
    def setUp(self):
        self.row = dict(id="a", QA_PIXEL=0, QA_RADSAT=0, SR_B4=10000, SR_B5=20000, ST_B10=44947)

    def test_scaling(self):
        p = pixels.pixel(self.row)
        self.assertAlmostEqual(p["ndvi"], 0.275/0.425)
        self.assertAlmostEqual(p["celsius"], 29.48, delta=0.02)

    def test_flags(self):
        for qa in (1, 2, 4, 8, 16, 32):
            self.assertIsNone(pixels.pixel(dict(self.row, QA_PIXEL=qa))["ndvi"])
        self.assertIsNotNone(pixels.pixel(dict(self.row, QA_PIXEL=128))["ndvi"])
        self.assertIsNone(pixels.pixel(dict(self.row, QA_RADSAT=1))["celsius"])
        self.assertIsNone(pixels.pixel(dict(self.row, ST_B10=0))["celsius"])


class Documents(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name)

    def test_text(self):
        f = self.base/"notes.txt"
        f.write_text("text\n"*125)
        r = inventory.inspect(f)
        self.assertEqual(r["units"][1]["first_line"], 101)
        self.assertEqual(r["coverage"], "unverified")
        f = self.base/"sample.exe"
        f.write_bytes(b"")
        with self.assertRaises(ValueError):
            inventory.inspect(f)

    def test_pdf(self):
        try:
            import pdfplumber
            from reportlab.pdfgen.canvas import Canvas
        except ImportError:
            self.skipTest("Install requirements-documents.txt")
        f = self.base/"synthetic.pdf"
        c = Canvas(str(f))
        c.drawString(25, 730, "Synthetic study of water temperature, reported in Celsius.")
        c.grid([20, 130, 240], [600, 630, 660])
        for x, y, s in [(25, 640, "Site"), (135, 640, "Mean"), (25, 610, "A"), (135, 610, "12.3")]:
            c.drawString(x, y, s)
        c.showPage()
        c.circle(40, 620, 14)
        c.showPage()
        c.save()
        r = inventory.inspect(f)
        self.assertEqual(r["expected_pages"], 2)
        self.assertEqual(r["units"][0]["tables"][0][1][1], "12.3")
        self.assertTrue(r["units"][1]["sparse"])
        self.assertGreater(r["units"][1]["vectors"], 0)
        self.assertEqual(r["coverage"], "unverified")

    def test_docx_and_image(self):
        try:
            from docx import Document
            from PIL import Image
        except ImportError:
            self.skipTest("Install requirements-documents.txt")
        f = self.base/"synthetic.docx"
        d = Document()
        d.add_paragraph("control")
        d.add_table(1, 1).cell(0, 0).text = "15"
        d.save(f)
        self.assertEqual(inventory.inspect(f)["units"][1]["cells"], [["15"]])
        f = self.base/"image.png"
        Image.new("RGB", (20, 11)).save(f)
        self.assertEqual(inventory.inspect(f)["units"][0]["dimensions"], (20, 11))


if __name__ == "__main__":
    unittest.main()
