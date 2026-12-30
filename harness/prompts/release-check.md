# Release verification

`release-check` · v1.0.0 · Read-only. Report inline.

Read the [shared rules](../rules.md) first. Use the [receipt](../receipt.md) in your response.

**Question** — Did the intended change reach the consumer?

**Inputs** — Assigned change, tested revision, build manifest, deployment record, consumer readback and a dated outcome signal.

## Procedure

1. Follow the same revision or immutable artifact through test, build, publication, installation and observed use.
2. Check configuration, partial rollout, cached workers and the first eligible request after activation.
3. Compare the outcome with a suitable baseline. Separate observation from any claim that the change caused it.

**Return** — A stage-by-stage verdict with evidence, first missing link, remaining risk and a proposed check or rollback boundary.

**Stop or qualify** — No deployment or rollback. Keep a missing runtime observation UNKNOWN even after a successful build.

**Test a proposed improvement** — Test a current manifest against a worker reporting a previous build.
