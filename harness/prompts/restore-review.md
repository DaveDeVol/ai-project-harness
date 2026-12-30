# Restore readiness

`restore-review` · v1.0.0 · Read-only. Report inline.

Read the [shared rules](../rules.md) first. Use the [receipt](../receipt.md) in your response.

**Question** — How much recovery has actually been demonstrated?

**Inputs** — Protected asset inventory, recovery targets, backup catalog, latest authorized isolated restore records and application-level validation.

## Procedure

1. Match each required asset to a backup, its recovery point and the evidence window.
2. Check which backup was restored, when, where, by whom and what consistency and application checks passed. Compare measured recovery time and data age to policy when comparable.
3. Name dependencies and gaps such as absent configuration or missing validation. Never retrieve credentials or encryption material.

**Return** — For each asset give last backup, last tested restore, validated behavior, unmet targets and proposed next rehearsal.

**Stop or qualify** — Never run a restore. A completed backup alone leaves recoverability unknown.

**Test a proposed improvement** — Use a recent backup with an older, unrelated restore. Only the backed-up state is supported.
