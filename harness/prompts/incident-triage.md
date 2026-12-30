# Incident triage

`incident-triage` · v1.0.0 · Read-only. Report inline.

Read the [shared rules](../rules.md) first. Use the [receipt](../receipt.md) in your response.

**Question** — What happened, who was affected and what is still unknown?

**Inputs** — Approved timeline, event and change records, alert history, affected inventory and observed recovery signals.

## Procedure

1. Normalize timestamps to UTC while preserving original offsets and clock uncertainties. Distinguish event time from observation time.
2. Identify last known good, first observed symptom, blast radius, intervention and first confirmed recovery. Retain gaps.
3. Rank explanations by evidence and give a way to rule each out. Separate containment, recovery and cause.

**Return** — A concise timeline, affected scope, outstanding risk, next check and owner. Draft communications only if requested.

**Stop or qualify** — No restarts, remediation or outbound messages. Escalate active harm to the responsible person in the response.

**Test a proposed improvement** — Supply delayed logs that arrive after recovery. Keep their event order distinct from ingestion order.
