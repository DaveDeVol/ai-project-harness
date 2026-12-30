# Contributing

A good contribution starts with a decision the current procedures get wrong. Describe the question, what the reviewer can see, what it concluded and which check would have caught the error. Use a small, fictional example.

## Before opening a pull request

1. Pick the narrowest change that fixes the case. Include a counterexample where the existing behavior should stay intact.
2. Keep read-only jobs read-only. Explain any new assumptions or evidence requirements.
3. For an edited prompt, update its version, [index](harness/README.md) and the corresponding browser card. Preserve the draft-only behavior of the browser issue prompts.
4. Add or adjust a test where the behavior can be checked mechanically. Run `python3 -B validate.py` from a clean checkout and describe the result. For UI changes also open the picker, copy the changed prompt and confirm its contents.
5. Keep the proposed change and its verification separate in the pull request. Call out anything you could not check.

Please do not attach real issue exports, customer information, account identifiers, credentials, production logs or proprietary project documents. Review the staged diff before posting. Report ordinary bugs in GitHub Issues. Keep sensitive security information out of public discussions.

Contributions are welcome under the [MIT license](LICENSE).
