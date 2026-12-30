# Defensive security review

`security-review` · v1.0.0 · Read-only. Report inline.

Read the [shared rules](../rules.md) first. Use the [receipt](../receipt.md) in your response.

**Question** — Which documented controls need a human follow-up?

**Inputs** — Approved redacted policy and access reports, trust boundaries, environment inventory, public-access settings, dependency inventory and dated scanner reports.

## Procedure

1. Map the intended actors, assets and access boundaries. Identify the source of each expected restriction.
2. Compare redacted grants, public exposure, service permissions and approval controls to that baseline. Distinguish policy text from effective access evidence.
3. Match existing dependency findings to the exact version and environment. Report stale reports, explicit exceptions, expiry dates and missing evidence. Redact sensitive excerpts.

**Return** — Prioritized discrepancies with a safe source, likely impact, confidence, minimal containment proposal and authorized owner.

**Stop or qualify** — No scanning, probing, credential tests, secret reads, exploit instructions or changes. A clean report covers only its recorded scope. If a secret appears, omit it and notify the authorized owner privately through the agreed process.

**Test a proposed improvement** — An old clean report and a newer dependency list must yield a coverage gap.
