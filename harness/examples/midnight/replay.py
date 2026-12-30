"""Replay a synthetic defect offline. Keep the discovery snapshot unchanged."""
import hashlib
import json
import unittest
from copy import deepcopy
from datetime import datetime, timedelta, timezone
from pathlib import Path

import after
import before

ROOT = Path(__file__).resolve().parent
MIDNIGHT = datetime(2025, 1, 2, tzinfo=timezone.utc)
DAY = timedelta(days=1)
TRIAL_HASH = "f0270c69231d77c349ec5de52efc350bf11abb310c202ebf09de85461e67bb7e"
AFTER_HASH = "c214010d9030c60e1a88affbcfce64edd685abc54da809c414d4503d1e0eee6b"


def digest(name):
    return hashlib.sha256((ROOT / name).read_bytes()).hexdigest()


def adjacent(function):
    return (function([MIDNIGHT], MIDNIGHT - DAY, MIDNIGHT),
            function([MIDNIGHT], MIDNIGHT, MIDNIGHT + DAY))


class DiscoveryRecord(unittest.TestCase):
    def setUp(self):
        self.template = json.loads((ROOT.parents[1] / "issue-template.json").read_bytes())
        self.trial = json.loads((ROOT / "trial-original.json").read_bytes())
        self.issue = json.loads((ROOT / "DB-0001.json").read_bytes())

    def check_shape(self, issue):
        # This exercise fills every scalar with text and uses lists of strings.
        self.assertEqual(issue.keys(), self.template.keys())
        for key, example in self.template.items():
            value = issue[key]
            if key == "resolution":
                self.assertIsInstance(value, dict)
                self.assertEqual(value.keys(), example.keys())
                for field, entry in value.items():
                    if field == "runtime_proof_or_explanation":
                        self.assertIsInstance(entry, str)
                        self.assertTrue(entry.strip())
                    else:
                        self.assertIsNone(entry, field)
            elif isinstance(example, list):
                self.assertIsInstance(value, list, key)
                if key != "related_ids":
                    self.assertTrue(value, key)
                for item in value:
                    self.assertIsInstance(item, str, key)
                    self.assertTrue(item.strip(), key)
            else:
                self.assertIsInstance(value, str, key)
                self.assertTrue(value.strip(), key)

    def test_template_and_open_status(self):
        self.check_shape(self.issue)
        self.assertEqual(self.issue["id"], "DB-0001")
        self.assertEqual(self.issue["kind"], "bug")
        self.assertEqual(self.issue["status"], "open")
        self.assertEqual(self.trial["independent_validation"], "pending")
        datetime.strptime(self.issue["found_utc"], "%Y-%m-%dT%H:%M:%SZ")

    def test_rejects_drift_in_memory(self):
        for key, wrong in (("observed", False), ("safe_reproduction", "one step"),
                           ("history", [42]), ("actual", "legacy field")):
            with self.subTest(key=key), self.assertRaises(AssertionError):
                self.check_shape({**self.issue, key: wrong})
        changed = deepcopy(self.issue)
        del changed["resolution"]["approval_ref"]
        with self.assertRaises(AssertionError):
            self.check_shape(changed)

    def test_original_evidence(self):
        self.assertEqual(digest("trial-original.json"), TRIAL_HASH)
        self.assertEqual(self.trial["revision"], "src/daybook.py SHA-256 " + digest("before.py"))
        for field in ("id", "status", "owner", "expected", "impact", "location"):
            self.assertEqual(self.issue[field], self.trial[field])
        for field, original in (("title", "summary"), ("observed", "actual"),
                                ("source_revision_or_edition", "revision"),
                                ("found_utc", "observed_utc")):
            self.assertEqual(self.issue[field], self.trial[original])
        self.assertEqual(self.issue["safe_reproduction"], [self.trial["reproduction"]])
        self.assertEqual(self.issue["acceptance_checks"], [self.trial["acceptance_test"]])
        self.assertEqual(self.issue["discovery_receipt_ref"], "trial-original.json#/discovery_receipt")
        self.assertTrue(self.trial["discovery_receipt"].startswith("R1."))
        self.assertCountEqual(self.issue["evidence_refs"], [
            "before.py", "trial-original.json#/revision",
            "trial-original.json#/expected", "trial-original.json#/actual",
        ])


class MidnightCheck(unittest.TestCase):
    def test_reproduced_bug_then_fix(self):
        self.assertEqual(digest("after.py"), AFTER_HASH)
        self.assertEqual(adjacent(before.daily_count), (1, 1))
        self.assertEqual(adjacent(after.daily_count), (0, 1))

    def test_calendar_membership(self):
        starts = [datetime(2025, 2, 1, tzinfo=timezone.utc) + n * DAY for n in range(-1, 3)]
        points = [t + timedelta(microseconds=u) for t in starts for u in (-1, 0, 1)]
        total = 0
        for a, b in zip(starts, starts[1:]):
            for event in points:
                self.assertEqual(after.daily_count([event], a, b), int(event.date() == a.date()))
            count = after.daily_count(points, a, b)
            self.assertEqual(count, sum(p.date() == a.date() for p in points))
            total += count
        self.assertEqual(total, after.daily_count(points, starts[0], starts[-1]))


if __name__ == "__main__":
    unittest.main(verbosity=2)
