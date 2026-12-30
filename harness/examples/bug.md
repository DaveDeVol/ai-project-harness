# A midnight bug in a disposable project

One event occurs at exactly midnight UTC on January 2. A daily count should include the starting midnight and exclude the next. January 1 should show zero and January 2 should show one. The [original function](midnight/before.py) counted it on both days.

To try this with agents, give the first session just that rule and the original function in a disposable project. Hold back the example records, the replay and the fix. The files below illustrate a single fictional issue. Keep them outside the live queue.

## Discover the bug and get back to work

> Check this function against the documentation. You may run a local boundary check and file one reproducible bug in this exercise’s private tracker. Use the capture prompt. Return to the documentation task. Do not edit the implementation.

The [original trial record](midnight/trial-original.json) preserves the filed ticket byte for byte, including discovery receipt R1. Its paths refer to the temporary project. The file called `src/daybook.py` there is `before.py` here. The UTC rule above restates the relevant requirement from that project's `docs/rules.md`.

[DB-0001.json](midnight/DB-0001.json) shows the **same discovery** in the [starter template](../issue-template.json). Use this version as a model for a new local record. The original summary became the title, the actual result became the observation, and the reproduction and acceptance test became lists. A reference such as `trial-original.json#/actual` points to the named field in that file. The trial assigned no priority, so the example leaves it unknown. The time is the original observation time. The only populated resolution field explains why this local function has no runtime requirement.

If another session reports “Yesterday’s count includes today’s first event,” compare the function, boundary and reproduction. They match DB-0001. Refer to that ID and resume the documentation check.

## Test the fix in a separate assignment

> Run the completion prompt for DB-0001 only. Add a failing regression, make a minimal local fix and run the tests. Return a receipt. No issue changes, publishing or deployment.

In the later repair trial, the regression got `(1, 1)` where it expected `(0, 1)`. The [fixed function](midnight/after.py) drops one equals sign. Both tests in that trial then passed. A separate calendar check passed all 36 comparisons across 12 timestamps and three dates, plus day totals and the combined window.

Those later results are separate from the original observation. The ticket remains **open**. The repair session had no authority to change it. A reviewer would still need to record what they checked on the specific revision and obtain closure authority before updating the record.

## Replay locally

From the directory containing `harness/`, run the following with Python 3.9+.

```sh
python3 -B harness/examples/midnight/replay.py
```

The [replay](midnight/replay.py) checks the reference against the template, verifies its evidence against the preserved trial and checks the bytes of both functions. It reproduces the original failure, checks the repair and runs the calendar comparisons again. This is a fresh local test, separate from the original trial. It never writes a ticket or supplies a second person's approval.
