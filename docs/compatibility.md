# Compatibility

All plugin formats share `plugins/engineering/skills/`. Small host manifests
carry packaging metadata, checked for consistency by repository validation.
Keep the canonical skill files in this layout.

## Release 0.6.1 scope

Version 0.6.1 preserves all six skills from main, including Taskforce, and adds
installation guidance and repeatable checks. The user explicitly skipped Cursor
verification for this release on December 22, 2026. Cursor remains unverified;
that skipped check does not block this preview release.

The historical twenty-case sample below covers the five pre-Taskforce workflows.
Their instruction bodies and invocation policy are unchanged in this release.
Taskforce's existing evidence is in its [validation record](validation/taskforce.md).
Release-artifact checks are recorded in [release verification](validation/release-0.6.1.md).

## Observed support

Checks started December 22, 2026 UTC. This checkout is engineering **0.5.0** at
`ec05c9e`; GitHub supplied **0.6.0** at `9635280`, including an additional
`taskforce` skill. These are different targets. No remote changes were made.

| Surface | Marketplace installation | Fresh-session discovery and behavior |
| --- | --- | --- |
| Codex CLI 0.167.0, local 0.5.0 candidate | Passed; installed files matched the source. | Four ordinary skills under `engineering:`; rephrase excluded from ordinary discovery and explicitly invocable. Ten focused cases passed. |
| Codex CLI 0.167.0, GitHub 0.6.0 | Add and installation passed; installed files matched the remote source. | Behavior of the newer release was not evaluated. |
| Claude Code 2.1.353, local 0.5.0 candidate | Passed in a separate configuration; installed files matched the source. Also exercised with fixture-local scope and normal authentication. | Fresh sessions registered five slash commands. Ten focused cases passed after sign-in, with user settings and hooks excluded and the native sandbox enabled. |
| Claude Code 2.1.353, GitHub 0.6.0 | Add and installation passed. | Behavior of the newer release was not evaluated. |
| Cursor editor launcher 3.33.23 | Editor marketplace route not verified. | Not verified. Launcher help says Grok Build; do not conflate it with another CLI. |
| Legacy Cursor Agent 2026.07.01-41b2de7 | Observed help has no marketplace subcommand; `--plugin-dir` is a different session-local route. | Requests still returned Authentication required after the sign-in opportunity. Behavior remains blocked. |
| Other Agent Skills clients | Not tested. | Not tested. |

The [installation record](validation/installation.md) holds detailed evidence and
authentication retry outcomes. The [procedure and cases](evaluation/installation/README.md)
make these checks repeatable. Structural validation, installation, discovery, and
behavior are separate claims. Cursor is intentionally outside this release gate. Its installation and behavior
remain unverified; the release does not claim full three-host compatibility.

## Invocation and tool requirements

Packaged Codex skills use `$engineering:<name>`. Claude Code registers
`/engineering:<name>`. An individually installed Codex skill can have the
unqualified name; install through one route per session to avoid duplicates.

`rephrase` is explicit-only. It supplies Codex's
`policy.allow_implicit_invocation: false` in `agents/openai.yaml` and
`disable-model-invocation: true` for hosts supporting that frontmatter extension.
The `agents/` file is invocation metadata, not an executable agent definition.
Hosts that ignore these settings cannot guarantee explicit-only loading through
packaging alone. The instructions also require intentional invocation.

The package has no bundled hooks or MCP servers. The five workflows below use
available host tools and identify gaps. `pr-description` can draft without a
hosting service; publishing needs an existing authorized hosting capability.
`handoff` needs file access. Verification depends on the runtime and tools
accessible in that host.

Taskforce uses the same explicit-invocation metadata as rephrase. Planning is
portable; team execution needs authorized native launch and result collection.
The lead relays decisions where direct peer replies are unavailable, including
staged handoffs on final-result-only hosts. See its [host guidance](../plugins/engineering/skills/taskforce/references/hosts.md).

## Packaging and publication

[Agent Plugins authoring](https://agent-plugins.org/plugin-authors/build-an-agent-plugin)
uses root `plugin.json` and immediate `skills/<name>/` children. Its current example
uses schema 1.1.0. This repository retains its tested 1.0.0 pin: the 1.1.0 schema
URL could not be retrieved during this check, and a pin change is not needed to
preserve the existing layout.

[OpenAI architecture](https://developers.openai.com/plugins/concepts/plugins)
supports skills-only packages when existing tools suffice. Add a server for a
concrete service capability such as live data, authentication, or controlled
actions. The official [Skills over MCP extension](https://modelcontextprotocol.io/extensions/skills/overview)
serves the same skill format remotely; host implementation is ongoing. Ordinary
MCP support does not establish support for loading skills over MCP.

Repository marketplaces differ from public directories. Follow the
[OpenAI submission guide](https://developers.openai.com/plugins/deploy/submission)
or [Claude publication guide](https://code.claude.com/docs/en/plugins/publish) for
those separate processes. OpenAI currently does not support adding an MCP server
to an existing skills-only public plugin. Public submissions and an MCP service
are outside this installation milestone.

Cursor's [plugin reference](https://cursor.com/docs/reference/plugins) redirected
to documentation branded Grok Build during this check. It describes the portable
and `.cursor-plugin` formats. Verify the actual installed surface and account
policy before claiming compatibility; a redirect proves neither an editor
installation nor legacy CLI behavior.
