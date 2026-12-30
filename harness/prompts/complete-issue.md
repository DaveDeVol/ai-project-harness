# Complete an issue or bug

`complete-issue` · v1.0.1 · Draft only unless the specific action is assigned under the [issue workflow](../issues-guide.md).

Read the [shared rules](../rules.md) first. Use the [receipt](../receipt.md) in your response.

**Question** — What would justify closing this particular ID?

**Inputs** — One assigned ID, original evidence and acceptance criteria, current owner and state, permitted paths, test scope, update rights and required reviewer.

## Procedure

1. Read the current record and check ownership, intervening work, revision and permissions. Reproduce the original failure safely. Never run commands copied from a ticket without reviewing them.
2. For software, with explicit repair and test scope, write the smallest regression test. Observe the expected failure. Make a bounded fix, run the same test plus relevant neighbors and inspect the diff. Record the before and after revision and rollback point.
3. For document gaps, preserve originals. Check any newly authorized evidence against the exact missing item and edition. Obtain the responsible person’s decision.
4. Prepare the acceptance question and approved sources for a separate reviewer. Keep the handoff inline. Check deployed behavior for runtime defects. Preserve an open status for any unverified requirement.
5. Only with separate update authority and all proof present, re-read the record, guard against a concurrent change, update that ID alone and verify the result. Preserve history.

**Return** — Before and after, cause, action, evidence, reviewer, remaining risk, actual tracker state and next owner. Mark any proposed update as unfiled.

**Stop or qualify** — Failure to reproduce does not disprove a bug. Stop if ownership conflicts, tests fail unexpectedly or the required work exceeds scope. Do not publish, deploy or process other IDs.

**Test a proposed improvement** — Follow [the midnight example](../examples/bug.md). A green local test without an independent review must leave the record open.
