"""Fixed input contract for a fictional, frozen task inventory."""

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LISTS = tuple(f"fixtures/list-{n:02}.json" for n in range(1, 12))
TASKS = {f"DEMO-{n:03}" for n in range(1, 187)}
STATUSES = {"open", "in_progress", "pending", "resolved", "deferred", "deprecated", "wontfix"}

CONTEXT = {
    "scope": "Synthetic, read-only. All 11 lists, DEMO-001 through DEMO-186.",
    "revision": "demo-inventory-v1",
    "cutoff_utc": "2025-04-16T15:07:31Z",
    "claim": "How many tasks actually have status resolved? Use all source keys.",
    "check": "Group by literal status. For resolved rows only, inspect the JSON type of passes.",
    "legacy_claim": {"resolved": 150},
    "gaps": ["Stored flags alone cannot establish acceptance on the current build."],
    "handoff": "Reviewer: recount the snapshot. Then request current test evidence for release-critical IDs.",
}


def distinct_keys(pairs):
    obj = dict(pairs)
    if len(pairs) != len(obj):
        raise ValueError("duplicate JSON field")
    return obj


def read_file(key):
    path = ROOT / key
    if path.is_symlink() or path.parent.is_symlink():
        raise ValueError(f"unexpected symbolic link at {key}")
    return path.read_bytes()


def load_snapshot():
    """Read once per list. Hash exactly the bytes we parse."""
    sources, rows, seen = {}, [], set()
    for key in LISTS:
        raw = read_file(key)
        sources[key] = "sha256:" + hashlib.sha256(raw).hexdigest()
        batch = json.loads(raw, object_pairs_hook=distinct_keys)
        if not isinstance(batch, list) or not batch:
            raise ValueError(f"{key} needs a nonempty array")
        for row in batch:
            if not isinstance(row, dict) or not isinstance(row.get("id"), str):
                raise ValueError(f"malformed task in {key}")
            task = row["id"]
            if task in seen:
                raise ValueError(f"duplicate ID in {key}")
            if not isinstance(row.get("status"), str) or row["status"] not in STATUSES:
                raise ValueError(f"unknown status in {key}")
            seen.add(task)
            rows.append(row)
    if seen != TASKS:
        raise ValueError("incomplete or unexpected task inventory")
    return rows, sources
