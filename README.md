# AI Project Harness

**Give the next agent enough evidence to check the last one’s work.**

I built this starter for a problem I kept running into. I could hand a coding agent yesterday’s summary and get a confident answer in seconds. Finding out which files it actually read, what failed on the first try and whether the fix reached a running service took considerably longer.

A **receipt** records the question, source versions, coverage, checks, results and open decisions. The harness gives each job a repeatable procedure. You can take a receipt into another session, use a different model or check the work yourself.

[Browse all 17 prompts](harness/README.md#prompt-index) · [See a sample receipt](harness/demo/receipt.json) · [Get the starter kit](https://github.com/DaveDeVol/ai-project-harness/releases/latest)

For the offline prompt picker, download **AI-Harness-Starter.zip** from the release, extract it and open **AI-Harness-Prompts.html** in your browser.

## Try to prove the dashboard wrong

A task dashboard reported 150 resolutions. What did it actually count? Run this from the project root with Python 3.9+ and the standard SQLite module. The example runs offline without an AI account or third-party packages.

```sh
python3 -B harness/demo/verify.py
```

```text
VERIFIED — 11 lists, 186 tasks, 150 dispositions, 129 resolved, 57 stored Boolean true.
CONTRADICTED — legacy claim of 150 resolved. Current acceptance remains unknown.
```

The check succeeds because the receipt correctly rejects the original claim. Nine deferred tasks, seven deprecated tasks and five marked `wontfix` accounted for the difference. A stored flag alone tells you very little about whether a particular fix works today.

[The producer](harness/demo/report.py) uses Python counters. [The verifier](harness/demo/verify.py) groups the underlying records in SQLite before reading [the receipt](harness/demo/receipt.json). Both share an input reader, so a mistake in that reader can affect both results. The [walkthrough](harness/demo/README.md) explains how to challenge the coverage assumption. Every record in the example is fictional.

## Use it on your project

| If you want to… | Start here |
| --- | --- |
| Run one review in chat | Open the [offline picker](AI-Harness-Prompts.html) from the extracted download. Select a job, copy the instructions and add your question and approved inputs. |
| Build a project-specific harness | Paste the [builder prompt](Build-My-AI-Harness.md) into a session scoped to your project. Review the generated files before use. |
| Adopt the procedures directly | Read the [job index](harness/README.md), [shared rules](harness/rules.md) and [receipt template](harness/receipt.md). Assign owners and identify the sources your project actually trusts. |

For a first run, try this in a session with the files available.

> Run the daily review from harness/prompts/daily-review.md. Use only the approved evidence I provide. What changed since the last verified handoff? Which changes reached their intended users? Start with the decision I need to make. Return a receipt in chat and leave all files alone.

For a second opinion, give a fresh reviewer the question and sources first. Ask for an independent result, then share the earlier conclusion. The [independent review procedure](harness/prompts/independent-review.md) shows how to handle contradictions and missing evidence.

## Three decisions worth keeping separate

**Filing, repairing and closing a bug each need their own authority.** In the [midnight example](harness/examples/bug.md), one event was counted on two adjacent days. A one-character fix passed the regression test. The [ticket](harness/examples/midnight/DB-0001.json) stayed open. The repair session had permission to edit the function and its tests. Closure still required review and a separate grant.

The same approach works with documents. [Compare two fictional drafts](harness/examples/exhibit.md) and see whether your reviewer spots a changed trigger, a changed time unit and a missing exhibit. No code required.

## Engineering notes

The 17 jobs cover daily handoffs, cloud operations, system maintenance, defensive security, incident triage, release verification, issue management and document review. [How the pieces fit](DESIGN.md) explains what the prompts can establish and which decisions belong to the operator.

The prompt picker runs locally in your browser. It has no model integration or analytics. The prompts guide behavior. Enforce permissions in your tools, sandbox and approved workspace. Keep real issue records, secrets and private receipts out of public repositories.

Run the release checks from a clean copy.

```sh
python3 -B validate.py
```

This checks the prompt index, local links, browser card structure, reproducible output, independent recount and both test suites. It does not call external services or score a model.

Created by [Dave DeVol](https://github.com/DaveDeVol) · [Writing on Medium](https://medium.com/@dave-devol) · [Contributing](CONTRIBUTING.md) · [Changelog](CHANGELOG.md) · [MIT license](LICENSE)
