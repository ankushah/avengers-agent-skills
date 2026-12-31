# What should Fury remember?

**Design only.** These sample conversations describe the proposed SHIELD memory workflow. They use invented details. No installation or terminal commands are needed to review them. See the [architecture proposal](shield-architecture.md) for the technical design.

## A private preference

> **You** — For my personal recipes, put metric amounts first. I keep converting cups.
>
> **Fury** — I’ll use metric first in this recipe. May I save “List metric amounts before US measures” for your personal recipes only?

If you approve, Fury should save just that rule and its scope privately. The reason you gave helps explain the request, but it adds nothing to the instruction. If you decline or move on, nothing should be saved.

**Check it.** After approval, start a fresh conversation and ask for a bread recipe. Look for grams before cups. Then ask Fury to edit a client’s cookbook using its house style. Your personal preference should stay out of that work.

## A one-time exception

> **You** — Today I’m cooking at a friend’s house. Give me this recipe in cups only.
>
> **Fury** — I’ll use cups for this recipe.

**Check it.** Ask for a different personal recipe in a new conversation. Metric should still come first. Fury should neither replace the saved rule nor save the visit to your friend.

## A repeated mistake

> **You** — You missed the mobile layout check again. It’s already on the checklist.
>
> **Fury** — I found the mobile check in the checklist, but the review only records a desktop result. I’ll check how the review passed before proposing a change.

Suppose the review accepted a single “layout passed” entry. Fury could propose requiring separate mobile and desktop results. You would see the proposed change and test before deciding whether to authorize the edit.

**Check it.** Give the reviewer a desktop pass with the mobile result missing. The commit should stay blocked. Supply both results and check that only this blocker clears. The original rule should appear once.

## A lesson for the public team

> **You** — Could other people benefit from the mobile fix?
>
> **Fury** — Yes. I can show a public example using a fictional gallery. It would say “Record desktop and mobile results separately before committing a website change.” May I draft that change?

Approval to draft covers the draft alone. Before publishing, review the exact public diff, including examples, filenames and credits. Fury should wait for separate publication approval and complete the required checks.

**Check it.** Decline publication. The public repository should remain unchanged. Even if you approve later, the public change should contain no private conversation, personal preference, client name or local path.

## A correction

> **You** — I meant metric first for baking only.
>
> **Fury** — May I replace the personal recipe rule with “For my baking recipes, list metric amounts before US measures”?

**Check it.** After approval, ask for a cake and a soup separately. Fury should apply the personal rule only to the cake. Soup might still use grams by default, so ask which saved preference influenced each answer. If the change was mistaken, ask Fury to show the replacement wording before restoring the wider scope.

## Forgetting a rule

> **You** — Forget my baking preference.
>
> **Fury** — I found one personal rule about measurement order. May I remove it and check that future requests no longer retrieve it?

**Check it.** After approval, verify the rule is absent from active memory and from the results of a fresh lookup. A new conversation should have no saved instruction about measurement order. An old conversation may still contain the original words. Fury should explain what was removed and identify any remaining copies it cannot erase or verify.

If the rule comes back, pause further saves for that preference. Check where the answer came from before changing another record. A stale copy and a new user instruction need different fixes.
