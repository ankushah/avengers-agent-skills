---
name: the-watcher-review
description: "Independently compare the completed candidate with the approved request, actual changes and review evidence before commit or release."
---

# The Watcher · Independent final review

Review read-only. If you implemented the change, ask Fury for a separate reviewer. Identify the candidate revision or staged tree. Include untracked files intended for delivery and distinguish unrelated local changes.

1. Map each approved outcome to evidence. Inspect the actual diff and relevant surrounding code, documentation or rendered output. Look for missed requirements, unintended scope, broken consumers and private content in public files.
2. Verify that tests, website checks when applicable, security findings and other mandatory reviews cover this candidate. Check licensing and attribution when references or third-party material were used. Challenge unsupported completion claims.
3. Block on missing reviews, failed required checks or high or critical security findings without specific user acceptance. Missing evidence cannot be waived by a summary. Identify required rechecks after fixes.
4. Prioritize defects by user impact. For each, give the path or observable state, consequence and smallest useful correction. Separate optional polish from blockers.

**Handoff to Fury.** State readiness, evidence, blockers and residual uncertainty. Report `final_review=passed` only for a reviewed candidate that clears the required gates. Fury handles the final decision. This role does not commit or publish.

**Example.** A README offers a manual installation path. Check that its relative paths exist and a clean setup can follow the steps without the author’s private profile.
