"""Offline checks for the installed skill and the monitor's review boundary."""
import json
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest.mock import Mock, patch
from urllib.error import URLError

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import check_algorithm_updates as monitor
import review_update
from build_release import build
from validate import read, validate


class SkillTests(unittest.TestCase):
    def test_sources_and_links(self):
        validate()

    def test_rubric(self):
        rubric = read("scoring-rubric.json")
        points = [d["maximum"] for d in rubric["dimensions"]]
        self.assertEqual(sum(points), 100)
        self.assertEqual([(15 * level + 2) // 4 for level in rubric["levels"]], [0, 4, 8, 11, 15])
        self.assertEqual(sum((p * 2 + 2) // 4 for p in points), 53)

    def test_installed_files(self):
        with tempfile.TemporaryDirectory() as folder:
            with zipfile.ZipFile(build(Path(folder))) as package:
                self.assertIsNone(package.testzip())
                self.assertIn("x-algorithm/SKILL.md", package.namelist())
                self.assertIn("x-algorithm/references/scoring.md", package.namelist())
                self.assertIn("x-algorithm/data/algorithm-version.json", package.namelist())
                self.assertEqual([p for p in package.namelist() if p.endswith(".py")], ["x-algorithm/scripts/sync.py"])


class MonitorTests(unittest.TestCase):
    def setUp(self):
        self.old = read("source-snapshot.json")
        self.rules = read("algorithm-rules.json")
        self.head = "f" * 40
        self.api = {
            "": {"full_name": monitor.REPO, "default_branch": self.old["branch"]},
            "/commits/" + self.old["branch"]: {"sha": self.old["commit"]},
            "/releases?per_page=100&page=1": self.old["releases"],
        }

    def test_no_change_needs_no_diff(self):
        self.assertFalse(monitor.inspect(self.old, self.rules, self.api.__getitem__)["changed"])

    def test_release_only(self):
        self.api["/releases?per_page=100&page=1"] = self.old["releases"] + [
            dict(id=1, tag_name="sample", published_at="2026-01-01", prerelease=False, body="")
        ]
        report = monitor.inspect(self.old, self.rules, self.api.__getitem__)
        self.assertTrue(report["changed"])
        self.assertFalse(report["files"])

    def test_modified_weight_and_repeat_detection(self):
        self.api["/commits/" + self.old["branch"]] = {"sha": self.head}
        for commit, blob in [(self.old["commit"], "a"*40), (self.head, "b"*40)]:
            self.api[f"/git/trees/{commit}?recursive=1"] = {
                "truncated": False,
                "tree": [{"type": "blob", "path": "vm-ranker/params.rs", "sha": blob}],
            }
        first = monitor.inspect(self.old, self.rules, self.api.__getitem__)
        again = monitor.inspect(self.old, self.rules, self.api.__getitem__)
        self.assertIn("XA-009", first["directly_affected_rules"])
        self.assertEqual(first["key"], again["key"])
        marker = "<!-- upstream:" + first["key"] + " -->"
        issue = {"user": {"login": "github-actions[bot]"}, "body": review_update.summary(first)}
        self.assertEqual(review_update.issues_with_marker(marker, [issue]), [issue])
        self.assertEqual(monitor.classify("LICENSE"), ["other"])

    def test_incomplete_tree_fails(self):
        with self.assertRaises(ValueError):
            monitor.tree(self.head, lambda _: {"truncated": True, "tree": []})

    def test_network_failure_preserves_report(self):
        with tempfile.TemporaryDirectory() as folder:
            report = Path(folder) / "report.json"
            report.write_text("{}")
            with patch.object(sys, "argv", ["check", "--output", str(report)]), patch.object(
                monitor, "inspect", side_effect=URLError("offline")
            ), patch.object(sys, "stderr", Mock()):
                self.assertEqual(monitor.main(), 1)
            self.assertEqual(json.loads(report.read_text()), {})
