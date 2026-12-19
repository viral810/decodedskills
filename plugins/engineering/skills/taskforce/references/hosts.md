# Host guidance

Use the current session's exposed tools and the host's documentation for the installed version. Team execution requires both teammate launch and a native way for one teammate to address another and receive a direct reply. A tool that sends messages only from the lead to its own workers does not satisfy the peer requirement. If the capability is missing, disabled, unconfirmed, or forbidden by session policy, return a plan with zero launches. Keep the user's current configuration intact.

## Claude Code

Invoke `/engineering:taskforce` when installed through DecodedSkills. If Agent Teams is enabled and the current session supports teammate launch and direct messaging, create the team through Agent Teams. Use the host's teammate identities for the roster and its shared task list to track assignments when available. If only ordinary subagents are available, use plan-only output. [Agent Teams documentation](https://code.claude.com/en/docs/agent-teams)

## Codex

Invoke `$taskforce` when installed through DecodedSkills. Check the current surface's collaboration tools. Some surfaces expose only parent-to-subagent messaging. Use plan-only output on those surfaces. If the session exposes a supported team interface with direct peer messaging, use its agent IDs for the roster and its native dispatch and messaging operations. [Codex multi-agent documentation](https://developers.openai.com/codex/multi-agent)

## GitHub Copilot CLI

Explicitly name or select `taskforce` after installing the individual skill where the host discovers it. `/fleet` can dispatch work in parallel. Fleet availability alone does not establish direct peer messaging. Use plan-only output unless the current version exposes native teammate-to-teammate replies in that mode and the session provides access to them. [Copilot CLI documentation](https://docs.github.com/en/copilot/how-tos/copilot-cli)

## Other hosts

Use the same launch and messaging capability check. On hosts that ignore explicit-invocation metadata, the skill body still requires the user to name or select it intentionally. Offer the same team plan when only single-agent execution or parent-mediated delegation is available.
