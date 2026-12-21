# Choosing a route

Inspect available operations and permissions in this session. Don't launch probes or change configuration. Prefer direct replies when confirmed. An unknown peer capability is fine if the lead can collect results.

| What the lead can do | Route |
| --- | --- |
| Launch, collect results and confirm peers can exchange replies | Direct |
| Launch, receive questions and send follow-ups or resume workers | Lead relay |
| Launch and collect terminal results only | Batch relay |
| Cannot confirm authorized launch and result collection | Plan only |

For lead relay, map roles to actual IDs. If workers must finish before resuming, have them return partial results and questions first. For batch relay, give the next worker a scoped handoff and verify the previous writer has finished. Never launch a duplicate just to deliver a message.

- [Claude Code](https://code.claude.com/en/docs/agent-teams) — use Agent Teams identities for direct messaging when enabled. Check ordinary subagents for relay capabilities.
- [Codex](https://developers.openai.com/codex/multi-agent) — check who can target each agent ID. Parent-only messaging supports relay.
- [Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli) — parallel dispatch via `/fleet` alone proves no messaging capability. Check result collection.
