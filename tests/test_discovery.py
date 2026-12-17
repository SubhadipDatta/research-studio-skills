"""Offline search-policy, evidence and routing regression checks."""
import json
import subprocess
import unittest
from urllib.parse import parse_qs, urlparse

import opencode_smoke as smoke
from test_release import ROOT, module, screen

queue = module("queue", "research-discovery")


class SearchPolicy(unittest.TestCase):
    def test_default_html_queue(self):
        term = 'heat & "water" + জল'
        plan = queue.build([term, term, "pond cooling"])
        self.assertEqual(len(plan["queries"]), 6)
        self.assertNotIn("scholar", json.dumps(plan))
        self.assertEqual(len({urlparse(q["first_url"]).hostname for q in plan["queries"]}), 3)
        for q in plan["queries"]:
            u = urlparse(q["first_url"])
            self.assertEqual(u.scheme, "https")
            self.assertNotIn("api", u.netloc)
            self.assertIn(q["query"], sum(parse_qs(u.query).values(), []))
            self.assertIsNone(q["executed_at"])
        for check in screen.coverage(plan):
            self.assertEqual(check["problems"], ["incomplete", "unverified"])

    def test_scholar_opt_in(self):
        self.assertEqual(queue.build(["alpha"], scholar=True)["queries"][-1]["engine"], "scholar")
        for engine in ("scholar", "api", "https://example.org"):
            with self.assertRaises(ValueError):
                queue.build(["alpha"], [engine])
        with self.assertRaises(ValueError):
            queue.build([" "])

    def test_subject_routes(self):
        urls = [q["first_url"] for q in queue.build(["heat"], ["pubmed", "arxiv"])["queries"]]
        self.assertEqual(urls, ["https://pubmed.ncbi.nlm.nih.gov/?term=heat",
                                "https://arxiv.org/search/?query=heat&searchtype=all"])

    def test_pagination_reordering_and_caps(self):
        q = queue.build(["alpha"])["queries"][0]
        q.update(executed_at="2026-12-17", stop="budget",
                 pages=[dict(cursor="a", ids=["1", "2"], next="b"),
                        dict(cursor="b", ids=["2", "1"], next="c")])
        self.assertEqual(screen.coverage({"queries": [q]})[0]["problems"], ["incomplete", "repeat"])
        q.update(stop="exhausted", pages=[dict(cursor="a", ids=[])])
        self.assertIn("unverified", screen.coverage({"queries": [q]})[0]["problems"])

    def test_wrf_requires_separate_article_proofs(self):
        from datetime import date
        hits = json.loads((ROOT/"examples/discovery/latest.json").read_text(encoding="utf-8"))
        rows = [screen.decide(h, None, "both", strict=True) for h in hits]
        ranking = screen.latest(rows, 5, date(2026,12,17), "both")
        self.assertEqual([h["title"][-1] for h in ranking["newest_candidates"]], list("CBA"))
        self.assertEqual(rows[3]["unresolved"], ["peer", "scopus"])
        self.assertEqual(rows[4]["unresolved"], ["scopus"])

    def test_latest_with_partial_evidence(self):
        from datetime import date
        item = dict(match="direct", relevant=True, year=2026, access="abstract",
                    source_locator="fixture", retracted=False, retraction_proof="notice index",
                    scopus=True, scopus_scope="article", scopus_year=2026, scopus_proof="record",
                    peer=True, peer_scope="article", peer_proof="review report", date_proof="publisher")
        records = [dict(item, title=str(i), published=stamp) for i, stamp in enumerate(
            ["2026-01-27", "2026-05-09", "2026-11-30", "2026", "2026-12-18", "2026-02-30"])]
        records.extend([dict(records[2], **change) for change in
                        (dict(peer_scope="journal"), dict(scopus=None), dict(date_proof=""))])
        rows = [screen.decide(hit, None, "both", strict=True) for hit in records]
        result = screen.latest(rows, 5, date(2026,12,17), "both")
        self.assertEqual([h["title"] for h in result["newest_candidates"]], ["2","1","0"])
        self.assertEqual([r["decision"] for r in rows[3:]], ["pending","exclude"]+["pending"]*4)
        self.assertEqual(len(screen.latest(rows, 1, date(2026,12,17), "both")["newest_candidates"]),1)
        with self.assertRaises(ValueError):
            screen.latest(rows, 0, date(2026,12,17), "both")

    def test_strict_screen(self):
        hit = dict(title="Synthetic pond", match="direct", relevant=True, year=2024, access="abstract",
                   source_locator="fixture A", retracted=False, retraction_proof="notice index",
                   scopus=True, scopus_scope="article", scopus_year=2024, scopus_proof="index A",
                   peer=True, peer_proof="journal policy and article type")
        def check(**changes):
            return screen.decide(dict(hit, **changes), {2024}, "both", strict=True)["decision"]
        self.assertEqual(check(), "candidate")
        for missing in ("match", "source_locator", "retracted", "retraction_proof", "peer_proof",
                        "scopus_proof", "scopus_year", "scopus_scope", "access"):
            self.assertEqual(check(**{missing: None}), "pending", missing)
        self.assertEqual(check(scopus_scope="journal"), "pending")
        self.assertEqual(check(scopus_year=2023), "pending")
        self.assertEqual(check(match="context"), "exclude")
        self.assertEqual(check(access="metadata"), "pending")
        self.assertEqual(check(retracted=True), "exclude")
        self.assertEqual(screen.decide(hit, None, "either", True, True)["decision"], "pending")
        self.assertEqual(screen.decide(dict(hit, access="full"), None, "both", True, True)["decision"],
                         "candidate")


class RoutingGate(unittest.TestCase):
    def test_no_false_pass(self):
        ok = dict(status="answered", skills=["data-analysis"], events=[["skill", "completed"]])
        self.assertTrue(smoke.passed("data-analysis", ok))
        self.assertFalse(smoke.passed("greeting", ok))
        for change in (dict(status="timeout"), dict(skills=[]), dict(skills=["code-review"]),
                       dict(skills=["data-analysis", "code-review"]), dict(events=[["read", "completed"]])):
            self.assertFalse(smoke.passed("data-analysis", dict(ok, **change)))
        self.assertTrue(smoke.passed("greeting", dict(status="answered", skills=[], events=[])))

    def test_optional_opencode_hook(self):
        from shutil import which
        if not which("node"):
            self.skipTest("Node.js required to test the optional JavaScript integration")
        subprocess.run(["node", "tests/router.mjs"], cwd=ROOT, check=True)
