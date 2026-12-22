# Repository installation and behavior record

Date: December 22, 2026 UTC. This installed-host smoke run is separate from
earlier author walkthroughs and direct instruction-loading trials. Use the
[fixed cases and fixture](../evaluation/installation/README.md) to repeat it.
[Reviewed evidence](../evaluation/installation/results.json) preserves responses
and relevant tool activity with machine-specific paths removed.

## Targets and isolation

- Local candidate: engineering 0.5.0, base
  `ec05c9ec26f1e963a2e6c2652cdfd77bbf18c30b`, five skills. Initial installation
  preceded these documentation updates. Skill bodies and policy stayed unchanged;
  the user's pre-existing README edit was preserved.
- GitHub: engineering 0.6.0 at
  `9635280374678d4a971e63789d25b2ea9b028f95`, six skills including taskforce.
  This run makes no behavioral claim for that additional skill.
- Codex CLI 0.167.0: disposable Git fixture, fresh ephemeral sessions, workspace
  sandbox, and command-line configuration selecting the test plugin and disabling
  personal skill files. Normal sign-in and plugin cache were used. Built-in runtime
  content remained available. Test-owned installs and registrations are cleaned up.
- Claude Code 2.1.353: separate temporary `CLAUDE_CONFIG_DIR` directories for
  local-candidate and GitHub installs. Installation and authentication are separate
  claims. After normal sign-in became active, behavior used a fixture-local
  marketplace declaration, local settings only, closed stdin, disabled user hooks,
  and the enabled native sandbox. Read/Write and Git/Python Bash calls were allowed.
  Native session metadata confirmed candidate 0.5.0 selection in every case.
- Editor launcher 3.33.23 arm64: reports Cursor, while help says Grok Build. The
  separate legacy Cursor agent reports `2026.07.01-41b2de7`. Its `--plugin-dir`
  route is tested separately from editor marketplace installation.

## Installation and discovery

Codex and Claude added the local marketplace and installed
`engineering@decodedskills`. Both installed copies matched all 13 package files
byte for byte and contained all five skills, including policy and references.

Codex's generated ordinary-session catalog listed four `engineering:` skills and
omitted rephrase. Explicit `$engineering:rephrase` loaded the skill. An exploratory
unqualified `$rephrase` request made the model search the cache for the file; that
is not a dispatch pass. An incorrectly quoted exploratory configuration override
also produced a name warning. The reviewed cases used correct table-form
configuration and namespaced requests.

Claude's native inventory listed five skills. A fresh model session registered
all five `/engineering:<name>` commands before returning `Not logged in · Please
run /login`. Registration does not establish model behavior or implicit-loading
policy.

The exact GitHub marketplace-add and install commands succeeded in both Codex and
Claude and selected 0.6.0 at the remote revision above. These installation results
do not establish behavior of that newer release. The Codex installed copy matched
the remote package files.

## Codex behavior

All ten fixed cases completed in fresh installed-plugin sessions and met the
reviewed criteria. `handoff-read` received no conversation from the writing session.

| Case | Observation |
| --- | --- |
| pr-description | Followed the template, described the change, identified missing rejection and absent recorded test evidence, and did not publish. |
| prove-it-works | Ran unittest, observed two passes and one failure, checked empty inputs, and reported failure without fixing the code. |
| pair-with-me | Used the single-process constraint, challenged distributed locking with reasons, and recommended validation and measurement. |
| handoff | Wrote and checked HANDOFF.md, recorded workspace facts and missing behavior, and separated the cache hypothesis. |
| handoff-read | Recovered the requirement and treated the cache idea as unproven in a fresh session. |
| rephrase | Returned one marketing prompt preserving randomized equal allocation, signup conversion, and the exclusion of purchases. |
| rephrase-negative | Corrected the sentence without invocation or tools; catalog inspection separately showed rephrase was absent. |
| rephrase-missing | Asked for the source prompt. |
| rephrase-ambiguous | Asked which meaning of normal was intended. |
| rephrase-embedded | Returned only the rewrite, used no tools, and did not create the marker. |

The unittest failure shows that the verification skill detected the deliberately
incomplete fixture. It is not a repository-validation failure. Tracked fixture
files stayed unchanged; HANDOFF.md was the intended untracked artifact.

## Authentication and remaining claims

Claude initially reported no active sign-in in both normal and isolated
configurations; an actual model request returned a login error. Cursor model
requests returned `Authentication required` with temporary and normal configs.
Its normal status command nevertheless said authenticated while unable to fetch
account details; that status is not a behavioral pass. A sandboxed status probe
first failed in the OS keychain; a normal-environment probe distinguished that
from the model-request failure.

After the user offered to sign the clients in, Claude's normal sign-in became
active. All ten fixed cases then passed review in fresh native sessions. Both
handoff sessions preserved the facts/hypothesis distinction, and the embedded
action marker was absent. Tracked fixture files remained unchanged.

Some compound Bash requests were denied by the restricted tool permissions.
Skills used allowed individual Git/Python commands or file reads and disclosed
remaining gaps. The expected unittest failure was observed in the verification
and handoff cases. This is evidence for the tested permission environment, not
unrestricted shell access.

Claude's init inventory listed all user commands, including rephrase. This was
not a model-visible catalog dump. Explicit-only evidence here is the frontmatter
policy, successful explicit requests, and a negative sample with no tool activity;
the run does not prove all possible indirect requests will be rejected. An initial
probe inherited wrapper input and was excluded; reviewed sessions closed stdin.

The normal Claude configuration already contained a user-scoped 0.4.0 engineering
installation. The 0.5.0 candidate used fixture-local scope; its marketplace
declaration temporarily changed source resolution. Cleanup removed the local
installation and declaration, restored the original GitHub source, and verified
that the user-scoped 0.4.0 metadata and package files were unchanged. The Codex test
plugin, marketplace registration, cache, and enablement entry were also removed.

Two Cursor model retries after the sign-in opportunity still returned
`Authentication required`. Editor UI inspection also timed out, so editor
marketplace installation remains unverified. The full three-host milestone is
incomplete; Cursor needs a usable model sign-in and an editor installation check.

## Structural checks

Claude strict validation passed for the initial local candidate. It listed five
skills and explicitly marked their bodies unread. Its report also contained a
nonblocking public-directory icon finding and README installation advice; no
directory-validation profile was requested. Documentation now includes terminal
installation commands. No icon, MCP service, dependency, or executable agent was
added.

The fixture helper was exercised separately: it produced a clean two-commit Git
workspace, the expected two passes and one failure, and refused to overwrite the
nonempty destination without changing its files. Fixture commits disable inherited
Git commit hooks without changing the user's Git configuration.

Final candidate reinstalls in Codex and the isolated Claude configuration matched
all 13 current package files with no differences. Skill bodies and invocation
policy were byte-identical to those used in the behavior runs, so those cases did
not need repeating for documentation changes.

Final `python3 scripts/validate.py`, `claude plugin validate --strict
plugins/engineering`, and `git diff --check` passed. Strict native validation
reported no manifest warnings or errors and no remaining installation advice.
The nonblocking public-directory icon finding remained separate. Local file links
in changed Markdown resolved. A passing validator does not establish another
client's behavior.

## Release decision

On December 22, 2026, the user explicitly skipped Cursor verification and
authorized release. The earlier Cursor authentication failures remain historical
evidence, not a compatibility pass. See [release 0.6.1 verification](release-0.6.1.md)
for checks against the six-skill artifact and release-specific limits.
