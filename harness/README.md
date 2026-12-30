# The AI harness starter

Pick a job, agree on the evidence, and give the next reviewer a way to check it. Most people can start with the daily review and one other prompt. No agents, hooks, scripts or permissions are installed.

**For a folder of documents or a chat.** Start with [the missing exhibit](examples/exhibit.md). Copy [the rules](rules.md), [the receipt](receipt.md) and [packet review](prompts/packet-review.md) into your approved workspace or paste them into a chat along with the fictional inputs. For your own material, use only documents and tools approved for that purpose. Keep sensitive details out of shared receipts. No coding required.

**For a software project.** Read the files before using them. Copy the unmodified `harness/` directory into a new location in your project if it has no such directory. If it already exists, compare and merge deliberately. Start with [the bug walkthrough](examples/bug.md) or the optional [Python and SQLite demo](demo/README.md). A Git checkout alone tells you nothing about the currently running version.

**For a custom set.** Instead of installing these sample files, paste the separate [builder prompt](../Build-My-AI-Harness.md) into a session scoped to an approved project folder. It can also generate plain-language cards directly in chat.

## First requests

> Read harness/rules.md, harness/receipt.md and harness/prompts/daily-review.md. Run a read-only daily review using the approved evidence I supply. Tell me what needs a decision. Without a verified handoff, give me a snapshot. Return the receipt here.

> In a fresh session, use harness/prompts/independent-review.md with the shared rules and receipt. Establish coverage and record your own findings from the original sources first. Wait for my prior report before comparing. Do not change anything.

## Prompt index

Entries are version 1.0.0 except complete-issue, which is version 1.0.1. Maintainer for every card is UNKNOWN until assigned by the team. The job owner is the person responsible for the decision. Assign these separately. Each filename without its extension is its unique ID. The roles described in a card never grant permissions.

### For every project

- [Daily review](prompts/daily-review.md) — What needs my decision today?
- [Independent review](prompts/independent-review.md) — Which claims survive a fresh check?
- [Improve the harness](prompts/improve-harness.md) — Which recurring follow-up can we eliminate?
- [Capture an issue or bug](prompts/capture-issue.md) — Can someone reproduce this side finding later?
- [Complete an issue or bug](prompts/complete-issue.md) — What would justify closing this particular ID?

### Software and operations

- [System maintenance](prompts/system-maintenance.md) — Which local resource or service needs attention?
- [Cloud provider review](prompts/cloud-review.md) — What differs between intended infrastructure and what the provider recorded?
- [Defensive security review](prompts/security-review.md) — Which documented controls need a human follow-up?
- [Change impact](prompts/change-impact.md) — Who could be affected by this change?
- [CI triage](prompts/ci-triage.md) — What does the first failing check actually establish?
- [Release verification](prompts/release-check.md) — Did the intended change reach the consumer?
- [Restore readiness](prompts/restore-review.md) — How much recovery has actually been demonstrated?
- [Incident triage](prompts/incident-triage.md) — What happened, who was affected and what is still unknown?

### Documents and professional projects

- [Packet review](prompts/packet-review.md) — What material did we actually receive?
- [Compare revisions](prompts/revision-comparison.md) — Which meaning-bearing words changed between these editions?
- [Source check](prompts/source-check.md) — Which assertions can another reader substantiate?
- [Commitment review](prompts/commitment-review.md) — Which commitments, decisions and prerequisites remain open?

## Tailor before routine use

Name your approved sources, responsibility boundaries, reporting window and baseline. Choose the system of record for issues. Set freshness and acceptance criteria using the actual project policy. Leave unknowns visible. Make one change at a time and replay a known failure and a clean case. Update the version of the affected card and its index entry together. Keep historical receipts bound to their original versions.

In a shared project use the existing tracker with its own access controls and concurrency checks. The optional empty `issues/` directory is for a single writer on a private local project. Never keep confidential records in a shared or public repository. Read [the issue workflow](issues-guide.md) before enabling any writes.
