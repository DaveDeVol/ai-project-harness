"""Produce a receipt on stdout. Nothing is written back to the project."""

import json
from collections import Counter

from snapshot import CONTEXT, load_snapshot


def classify(value):
    if value is True:
        return "true"
    if value is False:
        return "false"
    if value is None:
        return "missing_or_null"
    return "non_boolean"


def build_report():
    rows, sources = load_snapshot()
    statuses = Counter(row["status"] for row in rows)
    flags = Counter(classify(row.get("passes")) for row in rows if row["status"] == "resolved")
    disposed = sum(statuses[s] for s in ("resolved", "deferred", "deprecated", "wontfix"))
    return {
        **CONTEXT,
        "sources": sources,
        "counts": {
            "lists": len(sources),
            "tasks": len(rows),
            "by_status": dict(sorted(statuses.items())),
            "dispositions": disposed,
            "resolved_passes": dict(sorted(flags.items())),
        },
        "legacy_verdict": (
            "SUPPORTED" if statuses["resolved"] == CONTEXT["legacy_claim"]["resolved"]
            else "CONTRADICTED"
        ),
    }


if __name__ == "__main__":
    try:
        print(json.dumps(build_report(), indent=2))
    except (OSError, ValueError) as error:
        raise SystemExit(f"INCOMPLETE — {error}") from None
