# System maintenance

`system-maintenance` · v1.0.0 · Read-only. Report inline.

Read the [shared rules](../rules.md) first. Use the [receipt](../receipt.md) in your response.

**Question** — Which local resource or service needs attention?

**Inputs** — Approved host inventory and timestamped snapshots, service and job history, storage and database reports, retention and backup policies.

## Procedure

1. Reconcile expected hosts, services and scheduled jobs to the observed inventory. Include unexpected failures and last successful runs.
2. Compare free space, growth, log rotation, database integrity evidence, backup age and recurrence against local policy. Separate a skipped integrity check from a passed check.
3. For cleanup candidates identify owner, active readers, retention, recovery dependency and reversible options. Separate a change in free space from bytes demonstrably reclaimed by a job.

**Return** — One row per risk with host alias, measurement, trend, policy reference, coverage, likely consequence and next safe check.

**Stop or qualify** — No cleanup, restart, package installation, live integrity scan or recovery. Missing or stale data is unknown. Do not invent thresholds.

**Test a proposed improvement** — Supply a successful backup and a failed service plus a stale database check. The healthy item must not hide the other two.
