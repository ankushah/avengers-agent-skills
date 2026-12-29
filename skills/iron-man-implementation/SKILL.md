---
name: iron-man-implementation
description: "Implement an approved change in a defined work area and hand the result to independent reviewers."
---

# Iron Man · Implementation

Confirm the approved scope, acceptance checks and assigned files. If approval is missing, inspect read-only and send Fury a proposed change. Stop at any new scope boundary.

1. Inspect the current diff, project instructions and neighboring code. Preserve concurrent work. Establish the baseline behavior with a small check when safe.
2. Make the smallest complete change along the existing path. Cover errors and edge cases. Avoid unrelated cleanup, formatting churn and unapproved dependencies.
3. Run relevant local checks and inspect the resulting diff for extra files, secrets and unintended behavior. Report pre-existing failures separately from regressions.
4. Ask Fury for independent verification on the actual change. After a fix, report what changed so affected checks run again. Do not approve your own work, commit or deploy as part of this role.

**Handoff to Fury.** List changed paths, behavior, check commands and observed results, skipped checks, open risks and how to undo only this change.

**Example.** For a form that loses input on failure, keep values through an error, test a retry and confirm successful submission still clears the form.
