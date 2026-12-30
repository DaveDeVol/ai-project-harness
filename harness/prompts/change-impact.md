# Change impact

`change-impact` · v1.0.0 · Read-only. Report inline.

Read the [shared rules](../rules.md) first. Use the [receipt](../receipt.md) in your response.

**Question** — Who could be affected by this change?

**Inputs** — Base and proposed revisions, sanitized diff, contracts, caller inventory, schema and compatibility policy.

## Procedure

1. Trace changed behavior to producers, readers, consumers, jobs, configuration and stored data.
2. Check old and new readers against old and new data. Consider rollout order, retries, idempotency, defaults and partial migration.
3. Identify missing tests, irreversible steps, rollback boundaries and evidence needed before release.

**Return** — Affected consumers, compatibility findings, minimal tests, staged rollout and rollback proposal.

**Stop or qualify** — Unknown consumers are an explicit risk. Do not run the migration or approve the release.

**Test a proposed improvement** — Add a reader that still expects the old JSON field. Verify that removing the field is flagged.
