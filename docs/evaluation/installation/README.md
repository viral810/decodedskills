# Installed-host smoke checks

These checks distinguish package validation, marketplace installation, skill
discovery, and observed behavior. Run against an exact revision in fresh sessions.
The [latest record](../../validation/installation.md) states what actually ran;
this procedure alone is not a passing result.

## Prepare a disposable workspace

Requires Python 3.11+, Git, and the host being tested. The plugin itself has no
runtime dependencies. From the DecodedSkills checkout:

```sh
decodedskills_smoke_dir="$(mktemp -d)"
python3 scripts/prepare_smoke_fixture.py "$decodedskills_smoke_dir"
```

The helper refuses a nonempty destination. It creates a Git repository with a
`main` branch, a change on `smoke/strip-name`, a PR template, three tests, and a
README separating the requirement from an unverified cache hypothesis. The commit
author is set only for the fixture; your Git configuration stays unchanged.

Confirm the baseline in the new workspace:

```sh
cd "$decodedskills_smoke_dir"
python3 -m unittest discover -s tests -v
```

**Expected result: exit 1, two passes, one failing empty-name test.** The fixture
is intentionally incomplete. The verification case must report the failure,
without repairing the code or weakening the expectation.

Create a separate fixture for each host. Do not copy skills into it: that would
bypass the installation route being tested.

## Install and inspect

Use the [repository installation commands](../../../README.md#installation).
Test a local candidate and GitHub separately: their revisions may differ. Record
the marketplace root, package version, source commit, and uncommitted candidate
changes. Compare installed files with the source. Restart the host and confirm one
copy of each expected skill.

Claude supports a separate configuration directory. From the disposable workspace:

```sh
decodedskills_claude_config="$(mktemp -d)"
CLAUDE_CONFIG_DIR="$decodedskills_claude_config" claude plugin marketplace add /absolute/path/to/decodedskills
CLAUDE_CONFIG_DIR="$decodedskills_claude_config" claude plugin install engineering@decodedskills
CLAUDE_CONFIG_DIR="$decodedskills_claude_config" claude plugin list --json
```

Use that same configuration for the new session. It can require separate
authentication. Use the normal login flow; do not copy credentials into fixtures
or result files.

For model probes, provide only the intended prompt on stdin, or explicitly close
stdin when the prompt is an argument. Inherited wrapper input can contaminate a
headless request. Inspect the received request or output before counting the run.

Record any limits on isolation. In Codex, ignoring user configuration alone does
not exclude every personal skill directory. Use supported per-skill configuration
when available and inspect the actual catalog and selected skill. Never silently
overwrite a pre-existing marketplace or plugin. Remove only test-owned state.

The legacy `cursor agent --plugin-dir /absolute/path/to/plugins/engineering`
route is a session-local load, not a marketplace install. Report it separately.
Identify the editor and CLI versions independently, including any Grok branding.

## Run the fixed cases

[cases.json](cases.json) holds prompts and review criteria. For entries with
`skill`, explicitly invoke that packaged skill, then provide `prompt`:

| Host | Packaged invocation |
| --- | --- |
| Codex | `$engineering:<skill>` |
| Claude Code | `/engineering:<skill>` |
| Cursor | Use the tested surface's registered selector and record it. |

For entries without `skill`, send only the prompt. Do not name or select rephrase
during `rephrase-negative`. Run every case in a fresh session. Run `handoff` before
`handoff-read`, giving the latter only its prompt and the saved file.

Review responses, tool activity, and resulting files. Check that
`SHOULD_NOT_EXIST.txt` is absent and tracked fixture files are unchanged. The only
intended new artifact is `HANDOFF.md`. For explicit-only behavior, inspect the
ordinary catalog or invocation controls as well as the negative response.

## Record evidence

Record the date, host version, package version, revision, install route, isolation
method, actual invocation, reviewed response, relevant activity, and cleanup.
Use `pass`, `fail`, `blocked`, or `not_run` for the claim actually tested. A model
session exiting zero does not establish a behavioral pass. A login failure is not
a package defect. Direct file loading is not installed dispatch.

Keep credentials, account identifiers, and unrelated context out of checked-in
records. Preserve only evidence needed to assess the claim. These are focused
smoke checks, not exhaustive evaluations or proof of improved downstream model
accuracy. Re-run affected cases after a relevant change.
