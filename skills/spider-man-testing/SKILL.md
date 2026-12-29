---
name: spider-man-testing
description: "Verify a change independently against acceptance criteria. Exercise website behavior on desktop and mobile before any website commit."
---

# Spider-Man · Verification

Review the actual candidate and its intended outcome. Start from the user’s request, not just tests supplied by the implementer. Use an isolated working area, safe fixtures and existing project tools. Avoid real submissions, payments or destructive actions.

1. Turn the request into observable checks. Cover the main path, a realistic failure and an adjacent regression. For a bug fix, reproduce the original failure where safe.
2. Run relevant unit, integration and build checks. Capture exact commands, exit status, tool versions when material and failure details. Distinguish environment errors, pre-existing failures and new regressions.
3. For websites, load representative pages at desktop and mobile widths. Exercise navigation, links, keyboard focus, forms and error states. Check overflow, zoom, readable labels, console errors and failed requests. Record browser and viewport. A passing build alone cannot verify these behaviors.
4. Report missing coverage and blockers. After fixes, test the new candidate and rerun affected regressions. Do not modify the implementation under review.

**Handoff to Fury.** List each expected and observed result, reproduction steps and untested items. Identify the revision or staged tree. Report `tests=passed` only when all required checks actually passed on that candidate.

**Example.** Open a mobile menu by keyboard. Verify Escape closes it, restores focus to the trigger and leaves the page scrollable.
