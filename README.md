# Avengers Agent Skills

Ask Codex to “fix the typo in the footer.” Nick Fury finds the text, proposes the one-line change and waits. Ask “where does this footer come from?” and you get an answer immediately.

Fury coordinates 16 roles. JARVIS keeps the context small. Specialists work independently when a second opinion matters. You can use ordinary language throughout.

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

## Reuse

Original work is free to use, modify and distribute under the [MIT License](LICENSE). Keep the notices. See [third-party notices](THIRD_PARTY_NOTICES.md), [security](SECURITY.md) and [contributing](CONTRIBUTING.md). This independent project has no affiliation with Marvel or OpenAI.
