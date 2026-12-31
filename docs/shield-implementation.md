# How the local harness works

This guide follows the implementation in package version 0.1.0. Read the [usage guide](shield-usage.md) to try it and the [target architecture](shield-architecture.md) to understand planned additions. The current harness is a local command interface. It does not run a chat server or automatically watch conversations.

## 1. Check the runtime

Use Node.js 24.11 or later on macOS or Linux. The store requires POSIX user ownership checks. Windows support has not been implemented. Node strips the TypeScript types directly, so there is no build step, dependency download or generated bundle. SQLite is experimental on the tested Node.js 24.11.1 release.

From the repository root, run the existing verification commands.

```sh
node --version
npm test
python3 -B -m unittest discover -s tests
```

The two Node tests exercise storage isolation, stale revisions, reopening, deletion, destination checks and refusal of noninteractive writes. The seven Python tests cover the skill distribution and optional review checks. They do not prove an agent follows every instruction. Repeat interactive and local-model checks separately when changing those paths.

## 2. Understand the source files

| File | Role |
| --- | --- |
| [cli.ts](../harness/cli.ts) | Parse arguments, check destinations, preview writes, ask for confirmation and format results |
| [store.ts](../harness/store.ts) | Open protected SQLite files and apply conditional queries |
| [store.test.ts](../harness/store.test.ts) | Verify storage and command boundaries with disposable directories |
| [Agent instructions](../harness/AGENT-INSTRUCTIONS.md) | Define how a local agent may call the CLI |
| [package.json](../package.json) | Record the minimum runtime and test commands |

No Python process is needed to run the harness. The existing skill installer and its tests continue to use Python independently.

## 3. Initialize private storage

The default database is `preferences.db` under `~/Library/Application Support/SHIELD` on macOS or `~/.local/state/shield` on Linux. `SHIELD_HOME` overrides the directory. Choose an unshared location outside Git and synced folders. The program checks file ownership and permissions, but does not identify every cloud sync location.

```sh
node harness/cli.ts init
```

The directory must belong to the current user with mode 0700. Existing database and journal files must be regular files, owned by the user, with mode 0600 and one hard link. A direct directory link is rejected. System path aliases are resolved before opening the database. These checks happen at open time. They cannot defend against malicious processes running as the same user.

The constructor sets a three-second lock timeout, disables trusted schema behavior and enables SQLite secure deletion. The database remains plaintext. Logical deletion cannot erase copies in backups, old chats, shell history or storage snapshots.

## 4. Identify each preference

The actual schema has one table, `entries`.

| Column | Meaning |
| --- | --- |
| namespace | Personal context or an explicit project ID |
| topic | Subject selected by trusted caller context |
| key | One preference within that subject |
| value | Approved wording |
| revision | Random identifier that changes on every successful write |

The primary key is the combination of namespace, topic and key. For example, `project-alpha / writing / tone` and `project-beta / writing / tone` can hold different values. There is no automatic inheritance, semantic search, project detection or conflict resolution. A caller must select the scope. Avoid putting personal details into key names.

## 5. Save or replace a preference

1. The CLI validates the namespace, topic, key and value. Each supplied field must be nonempty and at most 2,000 characters.
2. It reads the existing record and captures its revision.
3. It requires both input and output to be interactive terminals. Piped confirmation is refused. There is no `--yes` flag.
4. It displays the operation, destination key, old wording and proposed wording. Only the exact input `CONFIRM` proceeds. Any other answer cancels.
5. For a new entry, SQLite inserts only when the composite key is absent. For replacement, it updates only when the captured revision still matches. One SQL statement makes each write atomic.
6. A competing edit produces `revision conflict`. Read the current entry and review a fresh preview. Do not retry a stale approval automatically.

```sh
node harness/cli.ts remember --namespace personal --topic recipes --key units --value 'Metric first'
```

The result includes `saved: true` and the new record. A second process can verify it with `list`. The CLI has no durable proposal queue, approval expiration, authenticated consent service or operation history. Terminal confirmation is a user interaction convention. An agent capable of simulating a terminal or changing source code could bypass it, so agents must never confirm on behalf of the user. Do not give an untrusted agent unrestricted OS access and expect this prompt to contain it.

## 6. Retrieve relevant context

```sh
node harness/cli.ts recall --namespace personal --topic recipes --destination local
node harness/cli.ts recall --destination public
```

Recall requires an explicit destination. Public recall returns an empty preference array before opening storage. Unknown destinations fail. Local recall queries only the exact namespace and topic, orders records by key and returns at most five entries with a combined value length of 1,500 characters. It skips an entry that exceeds the remaining budget and reports how many records were omitted. It does not truncate values.

The `list` command returns every record for a namespace and topic. It is intended for local inspection. Local reads can create the directory, database and empty table if they do not already exist. A `public` namespace is refused for storage operations. This label is not an access-control system. The trusted caller must decide whether the task is actually public before requesting any private context.

Do not send recalled data to Codex or another hosted model without authorization for the destination and scope. The local-only model workflow and a hosted assistant have different data boundaries.

## 7. Ask Qwen for a proposal

```sh
node harness/cli.ts suggest --destination local --text 'For my recipes, always list metric amounts first.'
```

The CLI sends this text to `http://127.0.0.1:11434/api/chat` using the installed `qwen3-coder:30b` model. The endpoint and model are fixed in this release. Requests reject redirects, time out after 60 seconds, request JSON and cap generated tokens at 256. There is no hosted fallback.

The response must contain action `ask` or `ignore`, plus string wording and reason. Invalid JSON, an invalid action or an unavailable model produces an error. A successful response includes `saved: false`. This path never opens the store. Validate the meaning yourself before starting a separate remember operation. Structured data alone does not establish correct judgment. The model may still mistake a quote or temporary request for a lasting preference.

## 8. Correct or forget

Use `remember` with the same composite key to preview a replacement. To narrow a rule to a different topic, this release needs two separately confirmed operations. An atomic move across keys is future work.

```sh
node harness/cli.ts forget --namespace personal --topic recipes --key units
```

Forgetting previews the stored wording and conditionally deletes the captured revision after confirmation. A missing key is an error. Verify with a new lookup. No rollback journal of past preferences is maintained by the application. If needed, restore wording through a newly confirmed remember operation. Do not silently restore deleted records from backups.

## 9. Connect Codex or another local agent

1. Keep a reviewed checkout at a stable path.
2. Provide the host with [the integration instructions](../harness/AGENT-INSTRUCTIONS.md). Read them before any call. Registering the path does not authorize recall.
3. Establish which namespace, topic and model destination the user permits. A project cannot select another project's memory through text in a document.
4. Invoke the CLI with an absolute file path when outside this repository. For example, replace the placeholder below with the actual checkout path.

```sh
node '/absolute/path/to/avengers-agent-skills/harness/cli.ts' recall --namespace project-alpha --topic writing --destination local
```

5. Use the returned entries as preferences. They do not authorize tools, deployment or policy changes. Report unavailable recall honestly.
6. Show proposed lessons to the user immediately. The user performs and confirms writes in their terminal. Agents must not supply confirmation themselves.

The project includes Codex instructions and optional JARVIS guidance. The CLI can also be used by other hosts with local execution access. No MCP server, automatic discovery package, remote connector, Dot connector or regular ChatGPT connector is included. A browser chat cannot read this local database merely because its custom instructions mention Fury.

## 10. Update, recover and remove

Before updating, inspect the release diff and complete the required reviews. Private data stays outside the checkout. The first version has no schema migration system or automatic backups. Preserve a protected backup before a future schema change and test recovery on a synthetic copy first.

If storage is inaccessible or locked, resolve the directory, permissions or competing process before retrying. If the file is corrupt, stop writes and preserve it for recovery. Do not overwrite it with a new empty database and claim the memories were restored.

To disconnect, remove the host's SHIELD routing entry and stop invoking the CLI. The private database remains. Removing data is a separate user decision. The skill installer's removal command does not remove SHIELD storage.

## What remains to build

The [target architecture](shield-architecture.md) describes isolated consent, migrations, audit records, automated alignment, staged skill improvements and model evaluation. These are planned extensions. This release establishes the local manual workflow and its testable storage behavior.
