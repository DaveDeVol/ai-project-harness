"""Independently count the fixed snapshot in SQLite before reading the receipt."""

import json
import sqlite3
from contextlib import closing

from snapshot import CONTEXT, distinct_keys, load_snapshot, read_file


def recount():
    rows, sources = load_snapshot()
    with closing(sqlite3.connect(":memory:")) as db:
        db.execute("CREATE TABLE tasks (id TEXT PRIMARY KEY, status TEXT, flag TEXT)")
        # Store JSON spellings so true, 1 and the string "true" stay distinct.
        db.executemany("INSERT INTO tasks VALUES (?, ?, ?)", (
            (row["id"], row["status"], json.dumps(row.get("passes"))) for row in rows
        ))
        statuses = dict(db.execute("SELECT status, COUNT(*) FROM tasks GROUP BY status"))
        flags = dict(db.execute("""
            SELECT CASE flag
                WHEN 'true'  THEN 'true'
                WHEN 'false' THEN 'false'
                WHEN 'null'  THEN 'missing_or_null'
                ELSE 'non_boolean' END AS kind, COUNT(*)
            FROM tasks WHERE status = 'resolved' GROUP BY kind
        """))
        total, disposed = db.execute("""
            SELECT COUNT(*), SUM(status NOT IN ('open','in_progress','pending')) FROM tasks
        """).fetchone()
    counts = {"lists": len(sources), "tasks": total, "by_status": statuses,
              "dispositions": disposed, "resolved_passes": flags}
    return counts, sources


def verify():
    counts, sources = recount()
    receipt = json.loads(read_file("receipt.json"), object_pairs_hook=distinct_keys)
    if not isinstance(receipt, dict) or receipt.get("sources") != sources:
        raise ValueError("snapshot differs from receipt")
    resolved = counts["by_status"].get("resolved", 0)
    old = CONTEXT["legacy_claim"]["resolved"]
    verdict = "CONTRADICTED" if resolved != old else "SUPPORTED"
    expected = {**CONTEXT, "counts": counts, "sources": sources, "legacy_verdict": verdict}
    # Comparing canonical JSON prevents Python's True == 1 from hiding a type change.
    if json.dumps(receipt, sort_keys=True) != json.dumps(expected, sort_keys=True):
        raise ValueError("receipt differs from independent recount or fixed scope")
    return (
        f"VERIFIED — {counts['lists']} lists, {counts['tasks']} tasks, "
        f"{counts['dispositions']} dispositions, {resolved} resolved, "
        f"{counts['resolved_passes'].get('true', 0)} stored Boolean true.\n"
        f"{verdict} — legacy claim of {old} resolved. Current acceptance remains unknown."
    )


if __name__ == "__main__":
    try:
        print(verify())
    except (OSError, ValueError, sqlite3.Error) as error:
        raise SystemExit(f"UNVERIFIED — {error}") from None
