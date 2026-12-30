# Capture now, finish separately

Use the existing tracker as the sole record when one is available. Map the [template](issue-template.json) to native fields and follow its ownership and access rules. With no tracker, use one private local JSON file per ID under `issues/`. Keep examples, instructions and templates outside that queue. If an empty directory did not survive extraction, create it only when authorized.

**Capture.** Include this exception in an assignment that permits it.

> While checking the documentation, you may file a confirmed, unrelated defect in the designated private tracker. Use [issue capture](prompts/capture-issue.md). This is filing authority only. Return the ID and finish the documentation review. Leave suspicions inline.

For the local option, require a single writer. Check the queue for duplicates including resolved records. Pick an unused opaque ID such as BUG-017 or ISSUE-017. Use only a simple prefix and digits. Reject links or paths out of the issue directory. Use exclusive creation, never clobber a file. Reopen it and verify the ID, open status and evidence before claiming success. On a collision, ambiguous write or interruption, reconcile rather than retrying blind. With concurrent writers or unreliable storage, return the draft instead.

**Repair.** Assign a particular ID and paths. A source edit, test run, tracker edit, publication and deployment are distinct actions.

> Run [bug completion](prompts/complete-issue.md) for BUG-017 only. You may modify the named function and its regression test and run the reviewed local tests. Do not change the issue record, commit or publish. Return the receipt for a second reviewer.

**Verification and closure.** A separate reviewer checks the same revision or edition and expected result from primary evidence. Record who checked what. If you have explicit authority to close that ID, compare the latest record with the one reviewed, confirm ownership and retain the opening evidence. Use the tracker’s conditional update or an exclusive local writer with a recoverable prior version and atomic replacement. If you cannot protect against concurrent edits, return a proposed update. Read back the record after any write. A missing reproduction, missing review or pending runtime check leaves the issue open.

For a document discrepancy, submit a proposed resolution to the responsible person. No authority to edit, submit, sign or distribute originals follows from issue tracking.
