# Designing a review another session can check

A useful report answers a question and leaves enough information for someone else to challenge the answer. Here is how I split that work.

| Responsibility | Where it lives | What to verify |
| --- | --- | --- |
| Choose a job | [Prompt index](harness/README.md#prompt-index) | Exact job ID, version, mode and owner |
| Set the boundary | [Rules](harness/rules.md) and the operator’s actual access controls | Permitted sources and actions, withheld inputs and stop conditions |
| Preserve the evidence | [Receipt](harness/receipt.md) | Reference time, source identity, expected inventory, inspected items, failed attempts and results |
| Challenge the conclusion | [Independent review](harness/prompts/independent-review.md) | Separate calculation, different assumptions, conflicts and remaining gaps |
| Correct the procedure | [Harness improvement](harness/prompts/improve-harness.md) | A missed case, a clean case, the proposed change and its effect |

## Start with the denominator

If eleven inventories were expected and only ten arrived, a valid count of those ten is still useful. A total for all eleven remains unknown. The runnable demo deliberately stops on incomplete input. A human review can keep the unaffected observations while flagging the gap.

The receipt records a digest of each input. That detects a mismatch against the saved snapshot. Anyone who can replace both the evidence and the receipt can create a new matching pair. Real deployments should protect their reference copies separately.

## Treat a passing test as one observation

A source change, a successful build, an installed artifact and an observed effect are separate claims. A reviewer with only a checkout can report on the first and may have evidence for the second. The [release check](harness/prompts/release-check.md) asks for consumer evidence before crediting rollout.

A [cloud review](harness/prompts/cloud-review.md) should treat a current healthy state and a week of recurring alarms as compatible observations. Check the relevant time window and what was missing. A healthy snapshot alone cannot reconstruct history.

## Keep prompts portable

The Markdown jobs work in a project folder. The self-contained browser edition includes the shared rules in every job and limits the issue cards to drafts. The builder is a separate setup request. It can propose files in chat or create a new folder with an authorized coding agent.

No service runs in the background. The examples do not integrate with your tracker, provider or deployment system. An organization adopting this pattern should connect its own approved evidence sources, enforce permissions outside the instructions and decide which conclusions require human review.
