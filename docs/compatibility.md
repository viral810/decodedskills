# Compatibility

All plugin formats share `plugins/engineering/skills/`. Small host manifests
carry packaging metadata, checked for consistency by repository validation.
Keep the canonical skill files in this layout.

## Supported hosts

Codex and Claude Code are the supported hosts. Other Agent
Skills clients, including Cursor, can install the skills through the
[general route](../README.md#other-agents), but releases are not tested there.
The `.cursor-plugin` manifests stay because Cursor needs that catalog to import a
repository. Repository validation keeps them consistent; nothing else checks them.

## Release 0.10.0 scope

Version 0.10.0 brings back `pair-with-me` with new instructions, tested in Claude
Code only. The other skills are unchanged.

## Release 0.9.0 scope

Version 0.9.0 removes `prove-it-works` and `pair-with-me`, and changes when
`rephrase` asks a question. Results below that name removed skills are historical.

## Release 0.8.0 scope

Version 0.8.0 removes `walk-the-diff`. The remaining skill instructions are
unchanged from 0.7.0.

## Release 0.7.0 scope

Version 0.7.0 adds `walk-the-diff`, `explain-it-back`, and `let-me-try`. They were exercised in Claude Code 2.1.357 only, loaded from this
checkout with `--plugin-dir`. Marketplace installation of 0.7.0 and all three
skills in Codex remain untested. See their [evaluation](validation/guided-development.md).

## Release 0.6.1 scope

Version 0.6.1 preserves all six skills from main, including Taskforce, and adds
installation guidance and repeatable checks.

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
| Other Agent Skills clients, including Cursor | Not supported or tested. | Not supported or tested. |

The [installation record](validation/installation.md) holds detailed evidence and
authentication retry outcomes. The [procedure and cases](evaluation/installation/README.md)
make these checks repeatable. Structural validation, installation, discovery, and
behavior are separate claims.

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
