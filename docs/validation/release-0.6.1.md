# Release 0.6.1 verification

Date: December 22, 2026 UTC. The user authorized release and explicitly skipped
Cursor verification. Cursor remains unverified and is outside this preview gate.

## Package

This release is based on main at `9635280` and preserves all six skills. All three
manifests use 0.6.1. The ZIP contains one `engineering/` folder with 16 files.
Its SHA-256 is:

```text
b05e1e1442327093341521262c4414bf788e5f9914f2678d1efb4578336263cc
```

Repository validation passed with six skills. Strict Claude validation passed for
both the source package and extracted ZIP in Claude Code 2.1.355. The validator
lists skills without reading their bodies. Its missing public-directory icon is
a nonblocking finding, outside this repository-install release scope.

Local-marketplace installation succeeded in Codex 0.167.0 and a separate Claude
configuration. Each installed copy matched all 16 files. Codex's test-owned plugin
and marketplace were removed afterward. Claude's test configuration is disposable;
normal user plugin settings were not changed.

## Behavior evidence

The twenty historical cases in [the installation record](installation.md) cover
the five pre-Taskforce workflows. Their instruction bodies and invocation policy
are byte-identical to those reviewed versions. Taskforce's files are unchanged
from main. Those twenty cases are not a live Taskforce execution evaluation.

Fresh requests invoked `$engineering:taskforce` from the installed release in
Codex and `/engineering:taskforce` from the extracted ZIP in Claude. Both produced
two-owner plans, preserved CSV and optional-status constraints, listed proposed
checks, identified the absent CSV implementation, and stopped at planning. No
worker launches or changes to the fixture's project files were observed. Claude
created its native `.claude/.cc-writes` bookkeeping directory.

These two samples test the plan-only boundary and explicit invocation. They do
not validate live dispatch, capability detection, routing, integration, or full
contract quality. Claude proposed extra null-status handling; that needs product
review before dispatch. See the [Taskforce record](taskforce.md) for other evidence
and its limits.

The [reviewed release evidence](../evaluation/installation/release-0.6.1.json)
contains the request, responses, activity, versions, and checksum. Whitespace,
manifest consistency, JSON, and changed Markdown file links were checked.

## Release boundaries

Cursor verification is skipped by explicit user instruction; compatibility is not
established. This is a preview released through the repository and GitHub. Public
plugin-directory submission is separate. No MCP service, new runtime dependency,
hook, or executable agent was introduced.
