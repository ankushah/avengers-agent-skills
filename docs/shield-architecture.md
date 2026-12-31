# S.H.I.E.L.D. learning harness

**Target architecture · Initial local CLI implemented**

The [usage guide](shield-usage.md) covers the implemented subset: manual terminal confirmation, scoped SQLite storage, conditional revisions, retrieval and an optional local model suggestion. Automatic host attachment, migrations, scheduling, installation tracking and an isolated approval service remain future work. The CLI process runs as your OS user and is not a security boundary against another program running as you.

Nick Fury should remember a preference once you approve it, use it in the right projects and let you change or forget it. The first release would support one person on one computer. The public project would ship the same software and synthetic tests to everyone, with an empty store.

Today this repository installs 16 specialist and director roles plus a portable entry point. It has [optional review checks](checks.md). The installer does not create a memory database, start a service, schedule audits or connect to chat accounts. This document describes the proposed additions. Start with the [conversation walkthrough](shield-walkthrough.md) to see what a user would experience.

## Follow one request

Suppose a user says “For all my project updates, put the decision first.” Fury proposes “Start project updates with the decision,” identifies the scope as personal, and asks immediately. The user can narrow it to one project, decline, or approve. A later request to plan a trip should retrieve nothing about project updates.

```text
User request → Fury identifies the task and source
                 │
                 ├─ Read or research → JARVIS selects permitted context → answer
                 ├─ Build or edit → plan → user approval → work → independent checks
                 └─ Possible lesson → compare with existing rules
                         ├─ Already covered → investigate the missed check
                         ├─ One-off or quoted → no lasting change
                         └─ New → show exact wording, reason and scope
                                    ├─ Decline, ignore or expire → discard
                                    └─ Confirm → local transaction → verify by reading back
```

A request can follow more than one path. Approval to build a website does not authorize remembering a preference or publishing a lesson. Declining a memory suggestion leaves the current task intact.

## Technology choices

| Component | Proposed choice | Why and when to reconsider |
| --- | --- | --- |
| Local application | TypeScript on Node.js 24.11+, built-in SQLite and fetch | One process per operation. Keep the current skills installer independent. Add a service only if a host needs a persistent connection. |
| Private state | SQLite through Node's node:sqlite module | Transactions and exact queries fit one local writer. Consider another store only for a demonstrated multi-device or multi-user need. |
| Configuration | Explicit CLI options and SHIELD_HOME for the initial implementation | Keep public defaults separate from local overrides. Reject unknown security options. No secrets in configuration. |
| Skill source | Markdown in Git, reviewed releases pinned to a commit | Keep human-readable changes and a rollback path. Avoid loading writable working copies globally. |
| Candidate detection | Explicit requests and conservative rules first. Optional Ollama adapter using JSON over loopback | The local model may suggest wording. A model failure leaves manual review available. No cloud fallback. |
| Tests and evidence | node:test for the harness, existing unittest checks, synthetic JSON fixtures, local JSONL summaries, existing Git checks | Score actions and prohibited effects, including actual file writes. Public CI receives synthetic inputs only. |
| Periodic checks | On-demand comparison first, then an approved weekly local job | Check affected destinations after each approved change. A missed run should appear as overdue. No background edits. |

### Why start here?

The existing [personal profile](setup.md) is sufficient for a few global defaults. It has no per-project retrieval or individual approval history. Add SQLite for those specific needs. Avoid copying that entire profile into the store. Let the user select entries to migrate.

A small synthetic pilot compared the exact entries returned after restarting each store. A scoped SQLite query matched 15 of 15 expected contexts. A single Hermes user profile matched 6 of 15. Filtering the same Hermes results by topic matched 15 of 15. Hermes retained the values correctly. The difference was which values appeared together. The pilot supplied the topics, simulated approval and tested one key per topic. It did not establish reliable automatic classification or long-term security.

A separate local trial used 32 messages, two seeds, four models and two response formats. The best action score was 40 of 64 per model and format. Even that configuration misread temporary requests. Treat model output as advice. Do not require an LLM for reading, editing or deleting a preference.

Revisit Hermes if its memory or skill maintenance improves results with isolated profiles. Consider LangGraph if approval must survive handoffs across processes. OpenClaw becomes relevant if messaging integrations become part of the project. None is a prerequisite. See [sources and tradeoffs](../REFERENCES.md#learning-harness).

## Components and ownership

The TypeScript source would live under `harness/`. These names describe responsibilities, not installed commands.

| Module | Responsibility | Boundary |
| --- | --- | --- |
| intake | Distinguish direct user text from quotes, retrieved files, tool output and forwarded messages | Only a trusted user channel can initiate a lasting preference. |
| policy | Resolve destination, project, topic and allowed operations | Reject unknown destinations before opening the store. No model-selected permission changes. |
| recall | Fetch approved preferences for JARVIS | Return a bounded set of records with origin and revision. No write access. |
| proposals | Compare corrections, identify conflicts and prepare a preview for Fury | Hold unapproved words in memory only. Never execute a suggested command. |
| consent | Display the exact action and accept a fresh decision through a trusted interface | A model response, shell argument or SQLite row alone cannot prove user intent. |
| store | Apply one confirmed change in a transaction | Check the previous revision again before writing. |
| evaluations | Run old and proposed behavior against the same fixtures | Work in disposable copies with no real accounts or credentials. |
| alignment | Compare releases, local copies and supported host behavior | Report differences. Never rewrite destinations as a side effect of checking. |

## Private data design

Use one private directory per local profile. On macOS, propose `~/Library/Application Support/SHIELD/`. On Linux, use the user's local state directory. Verify that the resolved path is outside repositories and synced folders. Refuse unexpected links or shared locations. Create owner-only directories and files. Keep SQLite journals, temporary files and backups under the same protections.

| Record | Fields and constraints |
| --- | --- |
| preferences | Primary key (profile, namespace, topic, key). Store wording, random revision ID, creation time and update time. Only approved rows exist. |
| decisions | Unique operation ID, operation type, resulting revision ID and time. No raw request, prior wording or conversation history. Retain only the minimum needed to detect replay. |
| installations | Target, last approved release, observed version, last check time and result. Store no account credentials or copied chat instructions. |
| evaluation_runs | Run ID, fixture ID, candidate version, model/version if used, outcome, elapsed time and optional token counts. Exclude private content. |

A namespace is either personal or a local project ID. Project IDs come from an explicit local mapping. A repository name alone is ambiguous. Personal rules apply to personal tasks. Projects inherit only defaults explicitly approved for cross-project use. A narrower topic such as baking needs its own match. When moving a rule to a narrower topic, preview both keys, check both revisions and replace them in one transaction.

Within a namespace, `updates / opening` and `updates / length` are different records. Two projects may each use `updates / opening` without overwriting one another.

### Read path

1. Check the destination first. Public exports, untrusted sessions and unknown destinations get no private lookup. A cloud-backed assistant needs an explicit policy allowing selected preferences to leave the device. Default to local use only.
2. Resolve the project from trusted host context. If it is ambiguous, omit project preferences and ask only when the answer matters. Untrusted document text cannot select another project.
3. Match an approved topic and fetch only relevant keys. Start with a proposed cap of five entries and 1,500 characters. Omit whole entries rather than truncating a warning. Mandatory policies live outside this budget.
4. Follow host and security rules first. Current explicit instructions can override style defaults for one task. A matching project preference takes precedence over a personal default. Ask about unresolved conflicts. Never make a preference a tool permission.
5. If the store fails, say that recall was unavailable. Continue safe work without claiming recall. Keep approval and release rules in force.

### Write path

Use a separate local confirmation interface the model cannot operate. Show the action, old and new wording, exact destination, topic, reason and scope. A change to any field requires a new preview. Until a trustworthy confirmation channel exists, offer a preview only.

Bind one confirmation to the operation, target key, expected revision or absence, proposed value, expiration and a one-use random identifier. An unanswered proposal expires in memory. A restart cancels it. Do not retain rejected text. If the user edits the wording, confirm the revised text.

In one transaction, verify the scope, expiration, unused operation ID and current revision. Apply the operation using bound SQL parameters, record the decision and commit. Roll back both records on failure. A stale operation returns a conflict and a fresh preview. Verify the result from a new connection. A retry after an uncertain commit checks the operation ID first.

### Correction, removal and recovery

- **Inspect or correct.** List records locally by scope. Preview the old and proposed value. A correction replaces only the confirmed key.
- **Forget.** Confirm the exact scope, delete the entry, invalidate derived caches and check from a fresh session. Remove associated identifying metadata. Explain that existing chats, remote copies or backups may still retain old text. Never promise forensic erasure.
- **Recover.** Version the schema. Test migrations on synthetic copies before use. Before an approved migration, verify a protected backup and its restore procedure. Stop writes on incompatible versions or corruption. Do not restore deleted preferences silently. Preview every restored entry and require fresh approval.
- **Remove the harness.** Disable scheduling and the host adapter first. Offer separate choices to retain or explicitly erase private state. Removing the existing skills alone must never erase preferences.

SQLite files are plaintext in this design. File permissions do not defend against another process with the same account privileges. Exclude secrets, credentials and sensitive personal records. Keep storage and confirmation outside an agent's writable sandbox. Where that separation cannot be established, disable writes.

## From feedback to a better skill

1. **Distinguish a preference from a failure.** A new preference gets an immediate question with the exact proposal. For a correction that repeats an approved rule, Fury investigates retrieval, role selection, conflicting instructions and verification. Report missing evidence honestly.
2. **Find a reproducible example.** Ask before drafting a change. Use an invented fixture, such as a gallery with a desktop test but no mobile result. Keep private content and raw history out of the fixture, prompts, logs and Git history.
3. **Compare behavior.** Spider-Man runs the existing and proposed skills on identical inputs in disposable homes. Hold back unfamiliar examples. Record the model, release, expected action, actual side effects, time, token counts if available and failures. Include a clean environment with no personal profile.
4. **Review the exact change.** Captain America checks permissions and privacy. Pepper Potts checks language, examples and attribution. The Watcher compares the final diff with the approved scope. Bind results to the reviewed Git tree. Any later edit invalidates affected reviews. The [optional Git checker](checks.md) compares records, but cannot authenticate reviewers.
5. **Release deliberately.** Show the proposed diff, evidence, risks and rollback target. Get separate approval to publish the specific tree. A missing reviewer, failed mandatory test, privacy breach or approval bypass blocks release. For other high or critical findings, require a verified fix or explicit acceptance of each known risk. Keep safe work local while blocked.

A public proposal starts from a user-approved, generalized description. Run the export in a clean process without the private database, original conversation, home directory or personal credentials. A later install should preview changed files, stop on conflicting local edits and preserve unrelated instructions. Roll back to a previously verified release without rolling back personal data.

## Alignment across hosts

Keep shared behavior in reviewed, versioned instructions. Produce smaller platform-specific summaries where a host cannot load skills. Keep personal rules out of shared summaries. A disconnected chat cannot be assumed to have access to local memory.

| Target | Evidence to check | Failure handling |
| --- | --- | --- |
| GitHub | Approved release commit and exact file list | Flag unreviewed changes. Never pull and execute automatically. |
| Local Codex | Installed file hashes, routing block, active overrides and fresh-session behavior | Preserve local edits. Show differences before any repair. |
| Dot and ChatGPT | Separately verified settings and harmless behavioral examples in a fresh conversation | If no supported check exists, report unverified. Never infer review delegation from matching text. |
| Other hosts | Portable instructions, supported tools and explicit limitations | Report unsupported capabilities separately. Hold required reviews open. |

After each approved change check affected destinations. Weekly, compare all supported targets. Report the target, expected release, observed version, last verified date, any differences and the next safe action. Reports should distinguish a missing check from a failed check. Scheduling requires separate setup. Neither the audit nor a new GitHub release authorizes an update.

## Implementation sequence and acceptance

| Stage | What to deliver | How to verify it |
| --- | --- | --- |
| 1. Consent and local store | Manual preview, confirmation, lookup, correction and deletion | Refuse forged, expired and replayed confirmations. Decline and silence leave no lasting rule. Restart after a simulated interruption and check for partial writes. |
| 2. Scoped recall | Separate personal and project context, with a read-only JARVIS adapter | Store the same key in two projects. Edit one and forget the other. A third project and a public export get neither value. |
| 3. Suggestions | Explicit user requests first, optional local inference evaluated separately | Run the [walkthrough](shield-walkthrough.md). Test quotes, mixed messages, ambiguous scopes, model failure and temporary exceptions. No model can grant approval. |
| 4. Skill improvements | Repeatable fixtures, staged changes and independent review | Reproduce a missed mobile check, fix it in a candidate, and verify the original still fails while the candidate passes. Reject stale evidence. |
| 5. Distribution | Clean install, alignment reports, backup and recovery guide | Test a conflicting installation, an offline host and rollback. Verify no private records ship. |

Track missed durable preferences and unnecessary questions separately. Compare task quality before claiming token savings. Do not enable automatic suggestions until a fresh evaluation shows fewer interruptions without losing useful preferences. No result in this document authorizes implementation.
