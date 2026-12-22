# DecodedSkills

Original, composable skills for agentic software development.

**Status:** v0.6.1 preview. The engineering plugin includes `pr-description`, `prove-it-works`, `pair-with-me`, `rephrase`, `handoff`, and `taskforce`. Installation and behavior results are tracked separately by host and revision in [compatibility](docs/compatibility.md). GitHub may serve a newer package.

## Local development

Requires Python 3.11+ for repository checks. The plugin itself has no runtime dependencies.

```sh
python3 scripts/validate.py
claude plugin validate --strict plugins/engineering
claude --plugin-dir ./plugins/engineering
```

The last command opens Claude Code with the local engineering plugin. Ask it to use `pr-description` to draft a PR/MR description.

## Installation

### Claude Code

Run these inside Claude Code:

```text
/plugin marketplace add viral810/decodedskills
/plugin install engineering@decodedskills
```

For a local candidate, replace `viral810/decodedskills` with the absolute path to your clone. Start a fresh session after installation. Invoke `/engineering:pr-description` to draft a description, or `/engineering:rephrase` followed by the prompt to rewrite.

The equivalent terminal commands are `claude plugin marketplace add <source>` and `claude plugin install engineering@decodedskills`. See the [repeatable installation checks](docs/evaluation/installation/README.md) for testing with a separate Claude configuration.

### Codex

Run in your terminal:

```sh
codex plugin marketplace add viral810/decodedskills
codex plugin add engineering@decodedskills
```

For a local candidate, replace `viral810/decodedskills` with the absolute path to your clone. Start a fresh session after installation. Packaged skills have a namespace: invoke `$engineering:pr-description` or `$engineering:rephrase`, followed by your request. The unqualified `$rephrase` name applies to a separately installed individual skill.

Use `codex plugin marketplace list` and `codex plugin list --marketplace decodedskills` to inspect the selected source and installation. These commands check installation, not workflow behavior.

### Cursor

The package includes both an Agent Plugins manifest and `.cursor-plugin` manifests. Current documentation describes repository imports through Dashboard → Plugins & MCPs → Team marketplaces, followed by installation from Customize. That route requires an eligible team plan and permissions. Use `https://github.com/viral810/decodedskills` as the repository source. This editor marketplace route has not been verified here. See the [current plugin documentation](https://cursor.com/docs/plugins), now branded Grok Build, and our [host-specific results](docs/compatibility.md).

For local authoring, the same documentation describes copying the plugin folder to `~/.cursor/plugins/local/engineering` and reloading the editor, if local imports are allowed. That local route also remains unverified here; it is separate from marketplace installation.

The installed legacy `cursor agent` CLI also exposes `--plugin-dir ./plugins/engineering` for a session-local package. That is a separate loading route; it does not test marketplace installation. Check the CLI version independently from the editor. Install through one route per surface to avoid duplicate skills.

### Other agents

Agents supporting Agent Skills can consume individual `plugins/engineering/skills/<name>/` directories. Agent-specific installation instructions will be added after testing. Install through one method per agent to avoid duplicate skills.

Repository marketplaces and public directory listings are separate distribution routes. This milestone verifies repository installs; it does not submit listings or introduce an MCP service.

## Engineering skills

- [pr-description](plugins/engineering/skills/pr-description/SKILL.md): explain the request and resulting behavior, include recorded insights and existing evidence, and flag gaps. Drafts by default; publishes only when explicitly requested.
- [prove-it-works](plugins/engineering/skills/prove-it-works/SKILL.md): verify implemented behavior with focused checks and report what the observed evidence supports, including remaining gaps.
- [pair-with-me](plugins/engineering/skills/pair-with-me/SKILL.md): examine engineering decisions with independent judgment, consequential challenges, alternatives, and evidence-based recommendations.
- [rephrase](plugins/engineering/skills/rephrase/README.md): explicitly request a copyable rewrite of an informal prompt using accurate domain terminology, preserving intent without executing the request. Works across domains.
- [handoff](plugins/engineering/skills/handoff/SKILL.md): write and check a short file for a fresh session, separating evidence from hypotheses and leaving assumptions open to user review. See its [validation record](docs/validation/handoff.md).
- [taskforce](plugins/engineering/skills/taskforce/SKILL.md): split a coding goal into independent assignments and coordinate workers directly or through the lead.

See [engineering usage](plugins/engineering/README.md) and the authoring validation records for [pr-description](docs/validation/pr-description.md), [prove-it-works](docs/validation/prove-it-works.md), and [pair-with-me](docs/validation/pair-with-me.md).

See the [rephrase validation record](docs/validation/rephrase.md) for invocation settings, earlier trials, and installed-host results.

## Repository layout

- `plugins/engineering/`: engineering plugin, with portable and host manifests.
- `plugins/engineering/skills/`: canonical engineering skills, shared across agents.
- `.claude-plugin/marketplace.json`: Claude Code plugin catalog.
- `.cursor-plugin/marketplace.json`: Cursor plugin catalog.
- `.agents/plugins/marketplace.json`: Codex plugin catalog.
- `templates/skill/`: authoring template, excluded from the installed skill collection.
- `scripts/validate.py`: dependency-free repository checks.
- `docs/`: compatibility notes and release checklist.

See [contributing](CONTRIBUTING.md) to add a skill and [compatibility](docs/compatibility.md) for validation limits.

For repeatable host checks, use the [disposable fixture and fixed requests](docs/evaluation/installation/README.md). Its test suite intentionally contains one failing case so verification skills must identify an incomplete implementation.

## Inspiration

We study the usability and distribution ideas behind [Matt Pocock’s skills](https://github.com/mattpocock/skills), [pstack](https://github.com/cursor/plugins/tree/main/pstack), [Superpowers](https://github.com/obra/superpowers), and [Han](https://github.com/testdouble/han). Our skill content and engineering approach will be authored independently.

## License

[MIT](LICENSE).
