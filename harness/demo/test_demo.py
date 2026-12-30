"""Exercise damaged inputs in memory. The checked-in files stay untouched."""

import json
import unittest
from pathlib import Path
from unittest.mock import patch

from report import build_report
from snapshot import ROOT
from verify import verify


def substitute(name, transform):
    """Change just one read, in both the reporter and the verifier."""
    original = Path.read_bytes

    def read(path):
        if path.name == name:
            return transform(original(path))
        return original(path)

    return patch.object(Path, "read_bytes", read)


class TestDemo(unittest.TestCase):
    def test_recount_matches_saved_receipt(self):
        self.assertEqual(build_report(), json.loads((ROOT / "receipt.json").read_bytes()))
        self.assertIn("CONTRADICTED", verify())
        counts = build_report()["counts"]
        self.assertEqual((counts["dispositions"], counts["by_status"]["resolved"]), (150, 129))
        self.assertEqual(counts["resolved_passes"], {
            "true": 57, "false": 15, "missing_or_null": 56, "non_boolean": 1
        })

    def test_tampered_claim(self):
        def tamper(raw):
            receipt = json.loads(raw)
            receipt["counts"]["by_status"]["resolved"] = 150
            return json.dumps(receipt).encode()

        with substitute("receipt.json", tamper), self.assertRaisesRegex(ValueError, "recount"):
            verify()

    def test_unchanged_counts_changed_bytes(self):
        with substitute("list-01.json", lambda raw: raw + b" "):
            with self.assertRaisesRegex(ValueError, "snapshot differs"):
                verify()

    def test_missing_list(self):
        def missing(_):
            raise FileNotFoundError("missing fixture")

        with substitute("list-08.json", missing):
            for check in (build_report, verify):
                with self.assertRaises(FileNotFoundError):
                    check()

    def test_duplicate_task(self):
        with substitute("list-01.json", lambda data: data.replace(b"DEMO-001", b"DEMO-002")):
            for check in (build_report, verify):
                with self.assertRaisesRegex(ValueError, "duplicate ID"):
                    check()

    def test_truncated_file(self):
        with substitute("list-11.json", lambda data: data[:-2]):
            for check in (build_report, verify):
                with self.assertRaises(json.JSONDecodeError):
                    check()

    def test_non_boolean(self):
        with substitute("list-01.json", lambda data: data.replace(b'true', b'"false"', 1)):
            flags = build_report()["counts"]["resolved_passes"]
            self.assertEqual((flags["true"], flags["non_boolean"]), (56, 2))
            with self.assertRaisesRegex(ValueError, "snapshot differs"):
                verify()


if __name__ == "__main__":
    unittest.main(verbosity=2)
