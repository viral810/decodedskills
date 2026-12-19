# DecodedSkills

Original, composable skills for agentic software development.

**Status:** v0.6.0 preview. The engineering plugin includes `pr-description`, `prove-it-works`, `pair-with-me`, `rephrase`, `handoff`, and `taskforce`. Host installation and end-to-end behavior still need testing.

## Local development

Requires Python 3.11+ for repository checks. The plugin itself has no runtime dependencies.

```sh
python3 scripts/validate.py
claude plugin validate plugins/engineering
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

For local development, replace `viral810/decodedskills` with the absolute path to your clone.

### Codex

Run in your terminal:

```sh
codex plugin marketplace add viral810/decodedskills
codex plugin add engineering@decodedskills
```

For local development, replace `viral810/decodedskills` with the absolute path to your clone.

### Cursor and other agents

Each plugin’s `plugin.json` uses the Agent Plugins format. A Cursor manifest is also included. Cursor marketplace publication is a separate step; this repository has not been listed there.

Agents supporting Agent Skills can consume individual `plugins/engineering/skills/<name>/` directories. Agent-specific installation instructions will be added after testing. Install through one method per agent to avoid duplicate skills.

## Engineering skills

- [pr-description](plugins/engineering/skills/pr-description/SKILL.md): explain the request and resulting behavior, include recorded insights and existing evidence, and flag gaps. Drafts by default; publishes only when explicitly requested.
- [prove-it-works](plugins/engineering/skills/prove-it-works/SKILL.md): verify implemented behavior with focused checks and report what the observed evidence supports, including remaining gaps.
- [pair-with-me](plugins/engineering/skills/pair-with-me/SKILL.md): examine engineering decisions with independent judgment, consequential challenges, alternatives, and evidence-based recommendations.
- [rephrase](plugins/engineering/skills/rephrase/README.md): explicitly request a copyable rewrite of an informal prompt using accurate domain terminology, preserving intent without executing the request. Works across domains.
- [handoff](plugins/engineering/skills/handoff/SKILL.md): write and check a short file for a fresh session, separating evidence from hypotheses and leaving assumptions open to user review. See its [validation record](docs/validation/handoff.md).

- [taskforce](plugins/engineering/skills/taskforce/SKILL.md): use the current session to plan independent coding assignments and launch teammates on hosts with direct peer messaging.

See [engineering usage](plugins/engineering/README.md) and the authoring validation records for [pr-description](docs/validation/pr-description.md), [prove-it-works](docs/validation/prove-it-works.md), and [pair-with-me](docs/validation/pair-with-me.md).

See the [rephrase validation record](docs/validation/rephrase.md) for invocation settings, author walkthroughs, and untested host behavior.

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

## Inspiration

We study the usability and distribution ideas behind [Matt Pocock’s skills](https://github.com/mattpocock/skills), [pstack](https://github.com/cursor/plugins/tree/main/pstack), [Superpowers](https://github.com/obra/superpowers), and [Han](https://github.com/testdouble/han). Our skill content and engineering approach will be authored independently.

## License

[MIT](LICENSE).
