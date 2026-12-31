# Avengers Agent Skills

Ask Codex to “fix the typo in the footer.” Nick Fury finds the text, proposes the one-line change and waits. Ask “where does this footer come from?” and you get an answer immediately.

Fury coordinates 16 roles. JARVIS keeps the context small. Specialists work independently when a second opinion matters. You can use ordinary language throughout.

## Start with one skill

[Read five worked examples](skills/general-agent/SKILL.md#five-requests-to-try) covering a website and repository audit, writing for teens, a subscription guide for adults, a photo calorie counter and a tool comparison.

For a host that reads Agent Skills, copy the [general-agent folder](skills/general-agent) into its skills directory. Otherwise paste the instructions into a new chat. Ask “Nick Fury, review my homepage for vague claims.” Expect suggestions before edits. Remove the copy to uninstall. The full Codex setup below includes this entry point alongside the 16 roles.

## Try it

Use a Mac or Linux machine with Git, Python 3.9+ and Codex. Review the [routing rule](codex/route.md) before you enable it. It applies across projects.

```sh
git clone https://github.com/ankushah/avengers-agent-skills.git
cd avengers-agent-skills
python3 scripts/setup.py install --dry-run
python3 scripts/setup.py install
```

Start a new Codex conversation. Ask “Change the title of my README to Field Notes.” Expect a plan and no file changes until you approve. If the plan never appears, see [setup, manual installation and removal](docs/setup.md).

## Three ways to use it

| Ask | What to expect |
| --- | --- |
| Compare two static site generators | Black Widow checks current sources, maintenance and fit. Fury explains what would change the recommendation. |
| Rewrite my homepage | Fury agrees on scope first. Pepper Potts flags vague claims and checks the copy in context. |
| Build a portfolio | Vision suggests a stack. Loki tests whether a simpler option would work. After approval, the team builds, tests and reviews it. |

[Meet the team and follow a build](docs/team.md) · [Optional Git and CI checks](docs/checks.md) · [Sources and tool choices](REFERENCES.md)

## What can stop a release?

A missing required reviewer, failed test or unresolved high or critical security finding stops Fury from committing or releasing. Only the user can accept a specific known risk. A missing review stays open.

These are instructions for Codex. Actual delegation depends on the session. Other tools and manual commits can bypass instructions. The optional checks validate recorded decisions. They cannot prove a reviewer did the work.

## Documentation

[Start with the documentation index](docs/README.md) for installation, architecture, step-by-step source walkthroughs and integration limits.

## Local learning harness

[Follow six conversations](docs/shield-walkthrough.md) to see when Fury would ask to remember a preference, investigate a repeated mistake or forget a rule. The [S.H.I.E.L.D. architecture](docs/shield-architecture.md) covers the technology choices, private storage, approvals, tests and release process. The [working CLI guide](docs/shield-usage.md) explains the first local implementation. Use Node.js 24.11 or later and start with `npm test`. The existing skills installer remains separate. The full architecture includes future features.

## Reuse

Original work is free to use, modify and distribute under the [MIT License](LICENSE). Keep the notices. See [third-party notices](THIRD_PARTY_NOTICES.md), [security](SECURITY.md) and [contributing](CONTRIBUTING.md). This independent project has no affiliation with Marvel or OpenAI.
