# Compatibility

All plugin formats use the same per-plugin `skills/` directory. Metadata is duplicated in small manifests and checked for consistency by CI.

| Surface | Packaging | Verification |
| --- | --- | --- |
| Agent Plugins | Per-plugin `plugin.json`, standard skill discovery | Local structural checks |
| Claude Code | `.claude-plugin/plugin.json` and marketplace | Run `claude plugin validate plugins/engineering`; installation smoke test required before release |
| Codex | `.agents/plugins/marketplace.json` pointing to engineering Agent Plugin | Installation smoke test required before release |
| Cursor | `.cursor-plugin/plugin.json` and marketplace | Installation smoke test required before release |
| Other skill-aware agents | Individual skill directories | Not tested yet |

The engineering plugin includes `pr-description`, `prove-it-works`, `pair-with-me`, `rephrase`, `handoff`, and `taskforce`. The skills have no bundled hooks or MCP servers. Taskforce planning is portable, while team execution uses the host's native tools. Manifest checks do not prove installation, discovery, or skill behavior in any host.

`rephrase` is explicit-only. It supplies Codex's `policy.allow_implicit_invocation: false` in `agents/openai.yaml` and `disable-model-invocation: true` in `SKILL.md` for hosts supporting that extension. The `agents/` file is invocation metadata, not an agent definition. Hosts that ignore these settings cannot guarantee explicit-only discovery through packaging alone. See its [validation record](validation/rephrase.md) for checks and remaining installation tests.

`taskforce` uses the same explicit-invocation metadata as `rephrase`. Team execution requires authorized launch and result collection. The lead relays decisions when direct replies are unavailable. Final-result-only hosts use staged handoffs. See the [host guidance](../plugins/engineering/skills/taskforce/references/hosts.md).

The [authoring validation record](validation/pr-description.md) contains synthetic walkthroughs and structural-check results. These do not establish installation or live behavior across hosts.

The [prove-it-works validation record](validation/prove-it-works.md) distinguishes author-run checks from installation and independent behavioral testing.

Authoring references checked November 19, 2026:

- [Agent Plugins manifest schema](https://agent-plugins.org/schemas/1.0.0/plugin.schema.json)
- [OpenAI plugin packaging](https://developers.openai.com/plugins/build/plugins)
- [Claude Code manifest reference](https://code.claude.com/docs/en/plugins-reference)
- [Cursor plugin reference](https://cursor.com/docs/reference/plugins)

`handoff` has passed structural checks and an author-run application. Live installation and clean-session dispatch remain untested. See its [validation record](validation/handoff.md). Engineering v0.6.0 remains a preview. See the [taskforce validation record](validation/taskforce.md) for evidence specific to this release.
