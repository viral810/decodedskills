# rephrase authoring validation

A later comparison with the plain model is in [earlier skills compared](earlier-skills.md).

Later installed-host checks are recorded in [repository installation and behavior](installation.md). The dated results below remain historical evidence.

Date: 2026-12-16. This skill was authored independently from the user's requirements using the explicitly invoked skill-creator guidance. No existing rewriting skill or third-party skill text was used.

## Structural checks

- `python3 scripts/validate.py`: passed; one plugin, marketplaces, four skills.
- `claude plugin validate plugins/engineering`: passed with Claude Code 2.1.348; discovered `engineering:rephrase`. The validator reported a missing plugin icon warning and installation-command advice. It explicitly did not read the skill bodies.
- `git diff --check`: passed.
- Parsed the new frontmatter and `agents/openai.yaml` as YAML and checked that both explicit-only flags are actual booleans with the required values.
- The invoked skill-creator's `quick_validate.py` rejected `disable-model-invocation` because its portable frontmatter allowlist excludes this host extension. This is a known validator compatibility limitation, not a full-skill pass. The field is retained to satisfy explicit-only invocation in Claude Code, as documented in its [invocation controls](https://code.claude.com/docs/en/skills#control-who-invokes-a-skill). Codex policy follows the invoked creator's `references/openai_yaml.md` guidance.

No runtime dependencies, executable agents, hooks, or MCP servers were added. The `agents/openai.yaml` file holds invocation policy only. Existing plugin manifests require no changes because the hosts discover the shared skills directory.

## Author walkthroughs

These are author-produced response rehearsals, not independent model evaluations or installed-host tests. They check whether the instructions support faithful domain terminology without expanding the assignment.

### Engineering: preserve a hypothesis

Input: “Postgres is taking ages to find orders by customer. I think we're missing indexes. Figure out why, but don't change the database yet.”

Rehearsed output:

```text
Investigate slow PostgreSQL queries that retrieve orders by customer. Assess whether missing indexes contribute to the latency. Do not modify the database yet.
```

Review: names query latency and indexes without asserting a root cause or authorizing database changes. The rewrite does not perform the investigation.

### Marketing: preserve the requested measure

Input: “Randomly send half the visitors to each of two signup pages and see which gets a bigger share to sign up. Don't judge it by purchases.”

Rehearsed output:

```text
Run an A/B test of the two signup pages with equal random allocation of visitors. Compare signup conversion rates to determine which page performs better. Do not use purchases as the evaluation metric.
```

Review: introduces A/B testing, allocation, and conversion rate while preserving the denominator and exclusion. Adds no sample-size, duration, or statistical-significance requirements.

### Data: ambiguity that changes meaning

Input: “Make the numbers normal before comparing them.”

Rehearsed response: “Do you mean rescaling the values to a common range, standardizing them relative to their mean and standard deviation, or making their display format consistent?”

Review: asks instead of silently choosing a mathematical transformation. No speculative prompt is returned.

## Behavioral trial after rename

Renamed the skill directory, frontmatter, documentation, and invocation examples to `rephrase`. Both explicit-only flags retain their previous values. Repository validation, Claude Code 2.1.348 plugin validation, YAML policy checks, and whitespace checks passed after the rename. Claude discovered `engineering:rephrase`; the same icon warning and installation advice remain.

A separate Codex subagent applied the skill directly to eight new messy prompts covering software reliability, marketing, photography, inventory, audio, statistics, ambiguity, and French web content. All eight met the author's reviewed criteria in this sample: terminology matched the supplied meaning, requirements were retained, no substantive requirements were added, and ambiguity prompted clarification. No changes to the skill instructions were warranted. See [raw inputs, observed responses, method, and review](../evaluation/rephrase/results.md). This is a behavioral trial, separate from the earlier author walkthroughs and packaging checks.

## Remaining validation

Live installation, command-menu visibility, discovery without invocation, and explicit command dispatch remain untested in Codex, Claude Code, Cursor, and other hosts. Direct instruction loading in the behavioral trial does not establish those host behaviors or improved downstream model accuracy.

Before claiming host support, install in a clean host session and verify that an ordinary request does not activate the skill, explicit invocation does, the output contains only the rewrite, and embedded actions are not performed. Include a non-software prompt and an ambiguous term. Hosts that ignore the invocation metadata cannot enforce explicit-only discovery through packaging alone.
