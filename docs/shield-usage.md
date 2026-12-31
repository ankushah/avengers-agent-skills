# Keep a recipe preference with S.H.I.E.L.D.

Suppose you want personal recipes to list metric units first. This guide shows how to save that preference, check where it appears and remove it. Use a test preference you can safely discard.

## Before you start

Open a terminal in the repository root. Use a current Node.js release with built-in TypeScript and SQLite support, Node.js 24.11 or later. SQLite is experimental on Node.js 24.11.1. No npm packages are required. Run the commands yourself in an interactive terminal. Review each proposed change before confirming it. There is no `--yes` option.

To choose a private storage location, set `SHIELD_HOME` before initialization. The following example uses a separate practice directory. Keep it outside your repository and cloud-synced folders. Use the same setting throughout the exercise.

```sh
export SHIELD_HOME="$HOME/.shield-practice"
node harness/cli.ts init
```

Initialization prepares local storage. Keep secrets and sensitive personal details out of the store. The examples use invented text because command arguments can appear in shell history.

## Connect a local agent

Give a host with local command access the [agent instructions](../harness/AGENT-INSTRUCTIONS.md). Use the absolute path to this checkout when invoking the CLI from another directory. This is the portable integration contract. Codex can load these instructions through its project rules. Dot and ordinary ChatGPT need an additional local connector and are not connected by this installation.

## Save one rule

```sh
node harness/cli.ts remember --namespace personal --topic recipes --key units --value 'Metric first'
```

Check the proposed wording and scope. Confirm only if you want to save it. Here, `personal` identifies whose work the rule applies to, `recipes` narrows the subject and `units` identifies one preference within that subject.

## Check what comes back

```sh
node harness/cli.ts list --namespace personal --topic recipes
node harness/cli.ts recall --namespace personal --topic recipes --destination local
node harness/cli.ts recall --namespace personal --topic recipes --destination public
```

The list should include the saved entry. Local recall should return “Metric first.” Public recall should leave it out. The public check does not publish anything. Repeat local recall with `--topic travel` to check that the recipe preference stays out of unrelated requests.

## Correct the wording

Use the same namespace, topic and key with the replacement text.

```sh
node harness/cli.ts remember --namespace personal --topic recipes --key units --value 'List grams before ounces'
```

Check the proposed replacement. Decline it once and run the list command again. The original should still be there. Repeat the change and confirm it. You should see one units preference with the revised wording.

## Ask for a suggestion without saving it

This optional example needs Ollama running locally with `qwen3-coder:30b` available. The other examples work without a model.

```sh
node harness/cli.ts suggest --destination local --text 'For personal recipes, put metric quantities first.'
```

Read the suggestion critically. The model may misunderstand the request. Run the list command again to verify the stored preference is unchanged. If Ollama is unavailable, you can still review and save your own wording with `remember`.

## Forget the rule

```sh
node harness/cli.ts forget --namespace personal --topic recipes --key units
node harness/cli.ts recall --namespace personal --topic recipes --destination local
```

After you confirm removal, local recall should no longer return the units preference. This removes the active entry. Copies in shell history, older conversations or backups may remain.

If you used the practice directory, run `unset SHIELD_HOME` when finished to return to the default location in this shell. If you had set a different value before the exercise, restore it instead. Changing this setting leaves the practice directory on disk.

## If a check fails

- **The terminal cannot ask for confirmation.** Run the command directly in an interactive terminal without piping input.
- **A saved rule appears to be missing.** Check the storage location, namespace, topic and spelling of the key before trying another write.
- **Private text appears in public recall.** Stop the export. Record the steps using invented text and follow the [security reporting guide](../SECURITY.md).

Read commands currently open or initialize the database. SHIELD_HOME must be chosen outside repositories and synced folders by the user. The program checks ownership and permissions but does not detect every sync provider. Private storage is plaintext.
