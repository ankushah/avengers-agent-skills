# Sources and choices

We used the [Codex skills guide](https://developers.openai.com/codex/skills/), [instruction discovery](https://developers.openai.com/codex/guides/agents-md/) and [subagent guide](https://developers.openai.com/codex/subagents/) to design the folder structure, global activation and independent reviews.

The following projects informed the shortlist for writing, context and design. All instructions here were written independently. No code, prompt pack or design asset was imported. We chose built-in Codex tools and Python's standard library to keep installation offline and avoid extra processes with access to user files.

GitHub API snapshot on 2026-12-29. None of these repositories was marked archived. Stars show interest. Repository license labels can miss exceptions, especially in collections. This is a comparison, not a security audit or permission to redistribute specific files.

| Owner and project | Stars | GitHub license | Decision or review question |
| --- | ---: | --- | --- |
| [conorbronsdon/avoid-ai-writing](https://github.com/conorbronsdon/avoid-ai-writing) | 7104 | MIT | Check generic phrases in context before editing. |
| [techczech/readability-skill](https://github.com/techczech/readability-skill) | 0 | MIT | Use readability as a diagnostic. Preserve necessary technical terms. |
| [b1rdmania/claude-plain-english-skill](https://github.com/b1rdmania/claude-plain-english-skill) | 65 | MIT | Write manual steps with a clear actor and verb. |
| [sickn33/agentic-awesome-skills](https://github.com/sickn33/agentic-awesome-skills) | 55902 | MIT | Discover candidates. Review individual files before importing anything. |
| [heydamir/unslop](https://github.com/heydamir/unslop) | 35154 | CC-BY-4.0 | Look for boilerplate across whole pages. Avoid bundling external text. |
| [rtk-ai/rtk](https://github.com/rtk-ai/rtk) | 91679 | Apache-2.0 | A command wrapper affects execution. Start with built-in summaries. |
| [ooples/token-optimizer-mcp](https://github.com/ooples/token-optimizer-mcp) | 619 | MIT | An MCP service adds a data boundary. Check permissions and retention first. |
| [tirth8205/code-review-graph](https://github.com/tirth8205/code-review-graph) | 33325 | MIT | Graph indexing may help large projects. Skip setup on small changes. |
| [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) | 129421 | Apache-2.0 | Use fragments only for internal handoffs. |
| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | 221732 | MIT | Challenge complexity before adding dependencies. |
| [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | 134955 | MIT | Review layout against the specific audience. |
| [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | 36511 | Unclear | Use framework guidance only where versions match. |
| [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md) | 148650 | MIT | Use as a design directory. Check rights for each asset separately. |
| [dickwu/apple-design-skill](https://github.com/dickwu/apple-design-skill) | 10232 | MIT | Check platform fit before recommending native design conventions. |
| [emilkowalski/skills](https://github.com/emilkowalski/skills) | 69154 | MIT | Review motion and interaction in context. |
| [openai/skills](https://github.com/openai/skills) | 30887 | Unclear | Compare packaging conventions. Check licenses per skill. |

To repeat the search, browse the [Codex skills topic](https://github.com/topics/codex-skills) and run `gh search repos "codex skills" --sort stars --limit 5`. The leading [Composio community collection](https://github.com/composio-community/awesome-codex-skills) had 17,702 stars. A directory helps discovery but adds little to a focused install.

Before adopting a tool, revisit the exact release, verify maintenance, dependencies, permissions, network access and advisories, then inspect the license of each file. Record the source revision and retain required notices. Leave uncertain material out.

## Learning harness

The [architecture proposal](docs/shield-architecture.md) draws on the following sources. They informed design decisions. No third-party runtime or model weights are included.

| Source | Design decision |
| --- | --- |
| [Python SQLite interface](https://docs.python.org/3/library/sqlite3.html) and [SQLite deletion behavior](https://www.sqlite.org/pragma.html#pragma_secure_delete) | Bind query parameters, group changes in transactions and distinguish logical deletion from secure erasure. |
| [Ollama structured outputs](https://docs.ollama.com/capabilities/structured-outputs) | Validate suggestion fields separately from the decision to save. |
| [Nous Research Hermes memory](https://hermesagent.com/docs/user-guide/features/memory) | Compare a shared session snapshot with topic-based retrieval before passing data to a model. |
| [LangGraph interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts) | Consider durable checkpoints for future multi-process approvals. |
| [OpenClaw memory](https://docs.openclaw.ai/concepts/memory) | Evaluate a separate assistant runtime only if broader integrations justify it. |
| [OpenAI skill evaluations](https://developers.openai.com/blog/eval-skills/) | Test observable behavior on repeatable tasks and hold back unfamiliar examples. |

The pilot results in the proposal are local observations on synthetic inputs, not published vendor scores. The model comparison used [Qwen3-Coder 30B](https://ollama.com/library/qwen3-coder:30b), [Qwen3 4B](https://ollama.com/library/qwen3:4b), [Gemma 3 4B](https://ollama.com/library/gemma3:4b) and [Llama 3.2 3B](https://ollama.com/library/llama3.2:3b). Each model has its own terms.
