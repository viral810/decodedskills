# DecodedSkills

Original, composable skills for agentic software development.

**Status:** v0.7.0 preview. The engineering plugin includes nine skills, listed [below](#engineering-skills). Installation and behavior results are tracked separately by host and revision in [compatibility](docs/compatibility.md). GitHub may serve a newer package.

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

### Other agents

Codex and Claude Code are the supported hosts. Other agents that read [Agent Skills](https://agentskills.io), including Cursor, can install the same skills with the open source `skills` CLI (requires Node.js). Run this in your project:

```sh
npx skills add viral810/decodedskills
```

Choose your agent and skills when prompted, or pass them directly, for example `--agent cursor --skill '*'`. You can also copy individual `plugins/engineering/skills/<name>/` directories into your agent's skills folder. Skills installed this way have no `engineering` namespace.

We do not test these skills in other agents. Install through one method per agent to avoid duplicate skills.

Repository marketplaces and public directory listings are separate distribution routes. This milestone verifies repository installs; it does not submit listings or introduce an MCP service.

## A light workflow

For a small change you understand, skip the skills: ask, look at the diff, run it, commit. For anything bigger, use only the step you need.

| Moment | Skill |
| --- | --- |
| You know what you want but not the words for it | `rephrase` |
| There is a real design choice to make | `pair-with-me` |
| You want to learn this part, not just ship it | `let-me-try` |
| The work splits cleanly between several agents | `taskforce` |
| The session is weighed down and you want a fresh one | `handoff` |
| You need evidence that it works | `prove-it-works` |
| You have to decide whether to accept a change | `walk-the-diff` |
| You need to be able to explain it yourself | `explain-it-back` |
| You are ready to share it | `pr-description` |
| You are about to put an app online for the first time | No skill: [ask a plain question](docs/validation/ship-check.md#what-to-do-instead) |

Most changes need one of these at most. No skill launches another. `let-me-try`, `explain-it-back`, `rephrase`, and `taskforce` run only when you ask for them.

## Engineering skills

- [pr-description](plugins/engineering/skills/pr-description/SKILL.md): explain the request and resulting behavior, include recorded insights and existing evidence, and flag gaps. Drafts by default; publishes only when explicitly requested.
- [prove-it-works](plugins/engineering/skills/prove-it-works/SKILL.md): verify implemented behavior with focused checks and report what the observed evidence supports, including remaining gaps.
- [pair-with-me](plugins/engineering/skills/pair-with-me/SKILL.md): examine engineering decisions with independent judgment, consequential challenges, alternatives, and evidence-based recommendations.
- [rephrase](plugins/engineering/skills/rephrase/README.md): explicitly request a copyable rewrite of an informal prompt using accurate domain terminology, preserving intent without executing the request. Works across domains.
- [handoff](plugins/engineering/skills/handoff/SKILL.md): write and check a short file for a fresh session, separating evidence from hypotheses and leaving assumptions open to user review. See its [validation record](docs/validation/handoff.md).
- [taskforce](plugins/engineering/skills/taskforce/SKILL.md): split a coding goal into independent assignments and coordinate workers directly or through the lead.
- [walk-the-diff](plugins/engineering/skills/walk-the-diff/SKILL.md): see what you did not ask for, which tests got weaker, and the few places worth reading before you accept a change.
- [explain-it-back](plugins/engineering/skills/explain-it-back/SKILL.md): explicitly ask to be quizzed on a change, and compare your predictions with what the code does.
- [let-me-try](plugins/engineering/skills/let-me-try/SKILL.md): explicitly ask to write the key part yourself, with the setup done and hints instead of answers.

The last three come from [research into developer pain points](docs/research/developer-pain-points.md). See their [evaluation](docs/validation/guided-development.md) and what is [planned next](docs/research/next-round.md).

See [engineering usage](plugins/engineering/README.md) and the authoring validation records for [pr-description](docs/validation/pr-description.md), [prove-it-works](docs/validation/prove-it-works.md), and [pair-with-me](docs/validation/pair-with-me.md).

See the [rephrase validation record](docs/validation/rephrase.md) for invocation settings, earlier trials, and installed-host results.

## Repository layout

- `plugins/engineering/`: engineering plugin, with portable and host manifests.
- `plugins/engineering/skills/`: canonical engineering skills, shared across agents.
- `.claude-plugin/marketplace.json`: Claude Code plugin catalog.
- `.cursor-plugin/marketplace.json`: plugin catalog for importing this repository in Cursor; not a tested route.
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
