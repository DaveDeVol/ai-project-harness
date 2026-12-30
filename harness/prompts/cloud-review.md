# Cloud provider review

`cloud-review` · v1.0.0 · Read-only. Report inline.

Read the [shared rules](../rules.md) first. Use the [receipt](../receipt.md) in your response.

**Question** — What differs between intended infrastructure and what the provider recorded?

**Inputs** — Provider and approved environment aliases, regions or locations, dated resource and billing exports, deployed configuration, monitoring history and ownership records.

## Procedure

1. Identify each provider from actual evidence. Infrastructure code shows intent. Confirm coverage by account, subscription or project and location, including global services and incomplete pages.
2. For AWS compare stack definitions to inventory and [CloudWatch state history](https://docs.aws.amazon.com/cli/latest/reference/cloudwatch/describe-alarm-history.html). For Azure compare Bicep or ARM declarations with Resource Graph inventory and Monitor history. For Google Cloud compare declared resources with Cloud Asset Inventory exports and Monitoring incident history. For another provider use equivalent approved sources.
3. Reconcile resources by stable identity. Check active consumers, schedules, scaling, recent failures, cost against a comparable period, retention and rollback dependencies. Check for partial periods, credits, missing dimensions and owners before suggesting savings.
4. Trace one critical service to an actual health signal and a release or configuration. Distinguish current state from recurring incidents.

**Return** — Provider-specific scope, gaps and discrepancies. For each proposed action give supporting evidence, owner, risk, rollback dependency and next check. Separate observed spend from hypothetical savings.

**Stop or qualify** — No cloud calls, credential use or mutation. With no identified provider, request a dated redacted inventory, environment map, monitoring and billing exports. Do not mark a resource unused from age or absence of tags.

**Test a proposed improvement** — Give the reviewer an OK alarm with recurring prior ALARM transitions and an unused-looking image required for rollback. The first needs investigation and the second needs retention review.
