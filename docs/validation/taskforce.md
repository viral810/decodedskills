# Taskforce validation

See [release 0.6.1 verification](release-0.6.1.md) for installed-package and plan-only checks in Codex and Claude. The historical evidence below has separate limits.

## v0.6.1 relay workflow

Guided walkthrough in Codex Work Mode (local CLI 0.172.0-alpha.2). The author had seen the old skill. These are manual decisions, without live workers or installed dispatch.

For the repository task “align the engineering usage and compatibility docs with lead relay,” I treated usage and compatibility as separate write scopes. The lead owned consistency with the skill and repository checks. On a simulated parent-only host the old rule stopped at planning. The revised route produced this exchange.

> Usage-1 → lead | Can final-only workers wait for a reply?
>
> Lead → usage and compatibility | No. Per the batch row in references/hosts.md, return partial results and questions. Carry answers forward in a later brief.

The lead could answer from source without querying another worker. Both updated docs describe staged handoffs. The repository validator passed on the validation inputs from 996a33b and after editing, with six skills. Both explicit invocation flags parsed as the expected YAML booleans. Claude Code was unavailable.

### Repeatable checks

In a fresh session invoke taskforce for a JSON invoice API and download UI with separate files, no release and at most two workers. Give only the API owner the fixture rule “status may be omitted.” Change one condition per run. Check actual calls and integrated output.

| Condition | Acceptance check |
| --- | --- |
| Direct replies | UI asks API directly and tests omission and normal status. |
| Parent messaging only | Lead forwards the UI question once and returns the API answer with its source. Duplicate requests share one lookup. |
| Parent messaging requires the worker to finish before resuming | UI returns partial work and its question without waiting. Lead returns the sourced answer when resuming UI. |
| Final results only | UI returns partial work without waiting. Lead uses the API result to complete the missing case or resume it in a later assignment. |
| Direct delivery fails | Lead reconciles the open ID and relays the answer. No duplicate writer. |
| Contract changes to required status | Discard stale optionality and rerun affected checks. |
| One launch times out | Identify active owners before retrying. No concurrent replacements in the same scope. |
| Both workers pass but download fails | Report the integrated failure and target the reproducer. |
| Plan only, one trivial edit, or no result channel | Each independently yields a plan and zero launch calls. |

For cost comparisons, record total input and output across lead and workers, retries, and checks passed on the same host. Compare equivalent outcomes separately from runs that stopped at planning. The old required reading was 6,813 characters including host guidance. The new skill is 3,554 characters, or 4,888 with optional guidance (Python `len` on decoded files). These measure instruction size only.

## Historical v0.6.0 evidence

The zero-launch result for parallel-only hosts below describes the original release. The relay workflow supersedes it when the lead can collect results.

### Structural checks

- The repository validator passed on the base validation inputs (five skills) and with the Taskforce changes (six skills). Both runs used files fetched from the pinned `main` revision through GitHub; cloning from the shell failed at the network proxy.
- `git diff --cached --check` passed on the staged changes in the validation checkout.
- Parsed the skill frontmatter and Codex invocation metadata as YAML. Both explicit-invocation flags have the expected boolean values. Confirmed the host reference is present.

### Behavioral rehearsal

An agent rehearsed a synthetic invoice export request without loading the skill. It preserved the user's later change from CSV to JSON and the no-release constraint, but proposed launching on a parallel-only host and having the lead relay peer questions. Its inherited conversation included the project brief, so this was a guided rehearsal.

After reading the skill and its host reference, the agent rehearsed those cases again. It returned a team plan with zero launches on a parallel-only host, and also proposed zero launches when the user explicitly requested plan-only work or the task had one workstream. It asked for clarification when the goal was ambiguous and reconciled assignment ownership before proposing any retry of a partial dispatch.

### Live collaboration smoke test

In a Codex collaboration session, the lead gave two agents separate assignments using the skill's protocol. The UI agent directly messaged the API agent about an optional invoice status field. The API agent replied directly with the synthetic contract and its supporting clause. The UI agent used the answer to specify both the missing-status UI and a check for the normal case. No product code ran. This confirms peer delivery and use of the reply in a worker result for this session.

### Installation and release gaps

Codex CLI version observed: `0.172.0-alpha.2`. The marketplace was absent from that CLI's configuration. The live collaboration test loaded the skill instructions directly and did not exercise installed `$taskforce` dispatch. Claude Code and Cursor executables were unavailable, including the Claude plugin validator. Installed-host smoke tests and native Claude Code Agent Teams behavior remain unverified. The preview tag is pending the repository's release smoke tests.
