# Set up Codex by hand

Suppose you want the same approval rule in two unrelated projects. Install once at user level. Leave each project's instructions in place.

1. Locate the Codex home directory. Use the value of `CODEX_HOME` if set, otherwise use `~/.codex`. Back up any existing `AGENTS.md` outside your repository. If `AGENTS.override.md` is active, resolve that conflict first.
2. Inspect the folders in [skills](../skills). Copy each of the 17 folders into the Codex home directory's `skills/` folder. For example, the director file should end up at `~/.codex/skills/nick-fury-director/SKILL.md` with the default home. Stop on a name collision, including a duplicate in `~/.agents/skills`.
3. Read [the routing rule](../codex/route.md). Append the entire block, including its comments, to the end of the home `AGENTS.md` after a blank line. Create the file if needed. Reconcile conflicting rules first.
4. Optionally create `avengers-preferences.md` next to that file. Write preferences such as “Use British spelling in my articles. Ask before adding a paid service.” Leave passwords, private client details and access keys out. Local files can still become model context.
5. Open a fresh Codex session. Ask where a file is defined, then ask to change it. Expect an immediate answer followed by an approval request. Check a second project with its own instructions.

## Using the installer

The [installer](../scripts/setup.py) performs the copies and appends the rule. Run it from the repository root as your normal user. Preview with `python3 scripts/setup.py install --dry-run`. Expect a destination and 17 skills. Run without `--dry-run` to apply. It leaves Git hooks and private preferences alone.

## Updates and removal

From the same checkout, preview with `python3 scripts/setup.py remove --dry-run`, then run `python3 scripts/setup.py remove`. Remove before updating the checkout. Review the new version before reinstalling. An empty instructions file may remain. Your personal profile stays in place.

For manual removal, delete only the marked block and the skill copies you added. Compare local edits first. Restore the backup only if you made no later changes. Restart Codex and verify your original project rules still apply.

## If something goes wrong

- **Conflict or interrupted copy.** Compare the reported path with the source. Save local differences. Remove only copies from this install manually before retrying.
- **Fury never appears.** Check the active Codex home, global override, project rules and instruction size. Ask Codex which instructions it loaded. See [instruction discovery](https://developers.openai.com/codex/guides/agents-md/) and [skills](https://developers.openai.com/codex/skills/).
- **No independent reviewer.** Check [subagent availability](https://developers.openai.com/codex/subagents/). Continue safe local work and leave the commit pending.
