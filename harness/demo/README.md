# Can you reproduce “150 resolved”?

These eleven JSON lists contain fictional tasks. The IDs, dates, list membership and exact bad flag are invented. The April 2025 cutoff labels a frozen exercise. Only the aggregate counts mirror the December 2026 review in the article. The separate midnight example records the time of its own trial. No accounts, packages or network access are required. Use Python 3.9+ with its standard SQLite module.

From the directory containing `harness/`, run these commands. All results go to the terminal.

```sh
python3 -B harness/demo/report.py
python3 -B harness/demo/verify.py
python3 -B harness/demo/test_demo.py
```

The old summary grouped 129 resolved tasks with 9 deferred, 7 deprecated and 5 marked `wontfix`. That gives 150 dispositions. A further 34 open, one in progress and one pending bring the inventory to 186.

Only 57 of the 129 resolved rows have a Boolean `true` in `passes`. Among the rest, 15 say `false`, 56 have no value or a null, and one has the string `"false"`. Try `bool("false")` in Python and you'll see why the code checks the type. You still need current acceptance evidence before calling a fix verified.

## What the second check buys you

`report.py` uses Python counters. It prints a new calculation without replacing the saved `receipt.json`. In a separate process, `verify.py` groups the original rows using SQLite in memory, checks the exact input bytes against the saved hashes, and compares the full saved receipt. A zero exit means the stored receipt reproduced, including its rejection of the old claim. A changed list, missing evidence or an altered count stops verification. The seven tests simulate changes in memory.

Both programs share the input reader, scope and status vocabulary in `snapshot.py`. An error there could fool both. A hash comparison also cannot establish who supplied the snapshot or protect against someone rewriting both files and receipt. In a real review, establish the expected inventory and baseline independently. Preserve the original files, including line endings, when trying the example.
