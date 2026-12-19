# Taskforce validation

## Structural checks

- The repository validator passed on the base validation inputs (five skills) and with the Taskforce changes (six skills). Both runs used files fetched from the pinned `main` revision through GitHub; cloning from the shell failed at the network proxy.
- `git diff --cached --check` passed on the staged changes in the validation checkout.
- Parsed the skill frontmatter and Codex invocation metadata as YAML. Both explicit-invocation flags have the expected boolean values. Confirmed the host reference is present.

## Behavioral rehearsal

An agent rehearsed a synthetic invoice export request without loading the skill. It preserved the user's later change from CSV to JSON and the no-release constraint, but proposed launching on a parallel-only host and having the lead relay peer questions. Its inherited conversation included the project brief, so this was a guided rehearsal.

After reading the skill and its host reference, the agent rehearsed those cases again. It returned a team plan with zero launches on a parallel-only host, and also proposed zero launches when the user explicitly requested plan-only work or the task had one workstream. It asked for clarification when the goal was ambiguous and reconciled assignment ownership before proposing any retry of a partial dispatch.

## Live collaboration smoke test

In a Codex collaboration session, the lead gave two agents separate assignments using the skill's protocol. The UI agent directly messaged the API agent about an optional invoice status field. The API agent replied directly with the synthetic contract and its supporting clause. The UI agent used the answer to specify both the missing-status UI and a check for the normal case. No product code ran. This confirms peer delivery and use of the reply in a worker result for this session.

## Installation and release gaps

Codex CLI version observed: `0.172.0-alpha.2`. The marketplace was absent from that CLI's configuration. The live collaboration test loaded the skill instructions directly and did not exercise installed `$taskforce` dispatch. Claude Code and Cursor executables were unavailable, including the Claude plugin validator. Installed-host smoke tests and native Claude Code Agent Teams behavior remain unverified. The preview tag is pending the repository's release smoke tests.
