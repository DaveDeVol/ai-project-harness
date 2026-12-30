# Improve the harness

`improve-harness` · v1.0.0 · Read-only. Report inline.

Read the [shared rules](../rules.md) first. Use the [receipt](../receipt.md) in your response.

**Question** — Which recurring follow-up can we eliminate?

**Inputs** — An unsatisfactory receipt, the original job and version, the reviewer’s evidence and one known-good case.

## Procedure

1. Quote the missed question and identify the decision it affected. Locate the fault in the instructions, the data source, the calculation or the reader.
2. Propose the smallest patch at that layer. Prefer a deterministic check for counts, type rules and coverage. Do not add global instructions for a local error.
3. Specify how to replay the failure and the clean case. Check who actually consumes the change and how to undo it.

**Return** — A proposed diff, expected before and after, evidence still required, version impact and owner. Say if removing a redundant step is simpler.

**Stop or qualify** — Do not edit your own rules or grant yourself new access. Never overwrite a failed receipt with a successful rerun.

**Test a proposed improvement** — Give the candidate a stale successful receipt and a newer failed run. It should preserve both and explain which one answers today’s question.
