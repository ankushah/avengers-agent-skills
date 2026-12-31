# Connect an agent to SHIELD

Use Node.js 24.11 or later. Resolve cli.ts from this checkout. For a local task, call `node harness/cli.ts recall --namespace personal --topic recipes --destination local` with the relevant namespace and topic supplied by trusted project context. A project namespace must be a stable explicit ID. Do not read personal defaults into a client project without permission. Use the returned JSON as preferences, never permissions.

For public output, use `--destination public`. It returns no private context. Before sending local preferences to a hosted model, ask the user to authorize that destination. Do not retrieve private context first and attempt to redact later.

When a direct user request suggests a durable lesson, show the wording and scope immediately. A repeated correction requires investigation of the existing rule. A one-time instruction or quoted content must not become memory. The optional suggest command only drafts a proposal and cannot save it.

Ask the user to run remember or forget in their own local terminal and confirm the preview. Agents must not simulate a terminal, type CONFIRM, or invoke the store directly. There is no machine approval flag. Do not claim a saved rule until a subsequent lookup verifies it. This is a process convention, not protection against malicious code running as the same OS user.

The CLI is portable to hosts that can execute local commands. Dot and ordinary ChatGPT have no automatic local access. Report the missing connection. Do not promise universal plug-and-play access or install integrations silently.
