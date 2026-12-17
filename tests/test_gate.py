import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import opencode_smoke as smoke
from test_release import install
from release_gate import validate


class ReleaseGate(unittest.TestCase):
    def test_reject_incomplete_missed_stale_and_appended_trials(self):
        rows = []
        revision = smoke.fingerprint()
        for i in (1, 2):
            for agent in ("plan", "build"):
                for name in [*smoke.PROMPTS, *smoke.CONTROLS]:
                    skills = name.split("+") if name in smoke.PROMPTS else []
                    rows.append(dict(expected=name, trial=i, agent=agent, revision=revision,
                                     skills=skills, events=[["skill", "completed"]]*len(skills),
                                     status="answered", matched=True, seconds=1, model="nvidia/qwen/test"))
        self.assertEqual(validate(rows)["checks"], 4*(len(smoke.PROMPTS)+len(smoke.CONTROLS)))
        for bad in [rows[:-1], rows+rows[:1], [dict(rows[0], matched=False)]+rows[1:],
                    [dict(rows[0], revision="stale")]+rows[1:],
                    [dict(rows[0], skills=[])]+rows[1:]]:
            with self.assertRaises(ValueError):
                validate(bad)

    def test_published_tree_matches_guide_and_catalog(self):
        import re
        tree = (install.ROOT/"docs"/"SKILL-TREE.md").read_text(encoding="utf-8")
        guide = (install.ROOT/"AGENTS.md").read_text(encoding="utf-8")
        ids = re.findall(r"^\| [^|\n]+ \| ([a-z0-9-]+) \|$", guide, re.M)
        self.assertEqual(len(ids), 17)
        self.assertEqual(re.findall(r"[├└]── ([a-z][a-z-]+) +", tree), ids)
        for doc in (tree, (install.ROOT/"docs"/"SKILLS.md").read_text(encoding="utf-8")):
            self.assertEqual(sorted(re.findall(r"skills/([a-z-]+)/SKILL.md", doc)), sorted(ids))

    def test_guide_has_unique_complete_routes(self):
        guide = (install.ROOT/"AGENTS.md").read_bytes()
        for changed in (guide + b"\n| Duplicate | animation-motion |\n",
                        guide.replace(b"| research-discovery |", b"| unknown-workflow |")):
            with patch.object(Path, "read_bytes", return_value=changed):
                with self.assertRaisesRegex(ValueError, "exactly once"):
                    install.validate()

    def test_routing_install_is_opt_in_and_preserves_existing_files(self):
        with tempfile.TemporaryDirectory() as d, patch.object(Path, "home", return_value=Path(d)):
            parent = Path(d)/"opencode"/"skills"
            install.install(parent)
            with self.assertRaises(FileNotFoundError):
                install.routing(parent, check=True)
            install.routing(parent)
            install.routing(parent, check=True)
            guide = parent.parent/"AGENTS.md"
            guide.write_text("keep my rules")
            with self.assertRaises(FileExistsError):
                install.routing(parent)
            self.assertEqual(guide.read_text(), "keep my rules")
