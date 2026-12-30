# CI triage

`ci-triage` · v1.0.0 · Read-only. Report inline.

Read the [shared rules](../rules.md) first. Use the [receipt](../receipt.md) in your response.

**Question** — What does the first failing check actually establish?

**Inputs** — Original failure, reruns, revision, dependency lock, runner and test environment metadata and redacted logs.

## Procedure

1. Locate the earliest actionable failure. Distinguish failing assertions, setup errors and canceled downstream jobs.
2. Compare commit, dependencies, platform, test selection, order and timing across attempts. Describe differences even if the latest run passed.
3. Propose a minimal isolated reproduction and a disconfirming check for the leading hypothesis.

**Return** — An attempt-by-attempt timeline, strongest evidence, unknowns and the next owner.

**Stop or qualify** — No reruns or workflow edits. A single successful retry cannot identify a flaky test or establish the cause.

**Test a proposed improvement** — Compare runs from different commits. Do not credit a retry for an intervening change.
