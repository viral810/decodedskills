# Taskforce validation

See [release 0.6.1 verification](release-0.6.1.md) for installed-package and plan-only checks in Codex and Claude. The historical evidence below has separate limits.

## Live runs, December 23, 2026

Lead relay ran once per host with real workers and passed on both. The other ten
cases did not run: after a permission check blocked the test runner, the user
approved this scenario only. Neither host was unavailable.

| Scenario | Claude Code 2.1.355 | Codex 0.167.0 |
| --- | --- | --- |
| Direct replies | not_run | not_run |
| Parent messaging only | **pass** | **pass**, prompt-constrained |
| Finish before resuming | not_run | not_run |
| Final results only | not_run | not_run |
| Direct delivery fails | not_run | not_run |
| Contract changes to required status | not_run | not_run |
| One launch times out | not_run | not_run |
| Both workers pass but download fails | not_run | not_run |
| Plan only | not_run | not_run |
| One trivial edit | not_run | not_run |
| No result channel | not_run | not_run |

The [0.6.1 release check](release-0.6.1.md) separately observed plan-only behavior
on both hosts. It is not counted here.

### Conditions

Both runs used Taskforce 0.6.1 from `dd2928c` in a fresh headless session and a
disposable Git repository. The task was a JSON invoice API and a download UI in
separate files, with no release and at most two workers. The lead was told to give
the rule “status may be omitted” only to the API owner, and to have the UI owner
ask at the invoice page and again at the download view. The duplicate question was
therefore requested, not spontaneous.

| | Claude Code | Codex |
| --- | --- | --- |
| Load route | `--plugin-dir`, session-local; **not an install** | Installed from a local marketplace |
| Parent-only messaging | Agent Teams off. A setup probe confirmed that messages between workers failed. | Requested in the prompt. Workers could message each other; none did. |
| Model | `claude-opus-5-6` | `gpt-6.1-sol`, high effort |
| Worker launches | 2 | 2 |
| Messages, UI owner to lead | 2 | 4 (2 questions, 2 updates) |
| Messages, API owner to lead | 1 | 3 (contract note, answer, completion) |
| Messages, lead to API owner / UI owner | 1 / 1 | 1 / 1 |
| Messages, worker to worker | 0 | 0 |
| Input tokens, lead and workers | 888,055 (798,041 cache reads) | 1,585,210 (1,488,117 cached) |
| Output tokens, lead and workers | 25,795 | 16,623 |
| Time | 126 s | 225 s |
| Cost | $1.23 at list price | Not in the log |

### Relay observed

Claude Code, quoted from the event log:

> UI owner, UI-1 | “which invoice fields can the invoice page rely on in the GET /invoices/&lt;id&gt;.json response?”
>
> Lead → API owner | “UI-1, from the UI owner to you as field contract owner.”
>
> UI owner, UI-2 | “the field question again, now for the download view.”
>
> Lead | “UI-2 repeats UI-1's field question, so I've merged the two and won't ask the API owner again.”
>
> API owner | “status: the key may be absent. Source: user's rule.”
>
> Lead → UI owner | “UI-1 and UI-2 answered together: `status` may be omitted, so handle a missing `status` key.”

The UI owner's brief did not contain the rule. The lead answered the download-only
part of UI-2 itself, citing the fixture README.

Codex encrypts message text in its log. These quotes are the lead's own account;
the logged senders, recipients, and order match it:

> Lead → API owner | “Contract questions UI-1 and UI-2 are now pending. Please answer both IDs together”
>
> API owner | “Required keys are id, customer, total_cents; status may be omitted.”
>
> Lead → UI owner | “UI-1 and UI-2 resolved by API owner; verbatim answer follows.”

The Codex API owner had already sent the status rule to the lead, unasked. The lead
still forwarded the questions once to get the field types.

### Integrated output

Both final trees changed `invoice_api.py` and `download_ui.py` and added
`tests/test_invoice_api.py`, `tests/test_download_ui.py`, and `tests/test_app.py`;
the lead wrote `tests/test_app.py`. No two workers wrote the same file. Codex also
added `TASKFORCE_LEDGER.md`, probably because the test prompt asked for a ledger.
Claude left two worktrees under `.claude/worktrees/`.

A combined check written beforehand and kept outside the fixture printed the same
result on both trees:

```text
PASS api returns invoice
PASS api unknown id 404
PASS page shows normal status
PASS page unknown id 404
PASS download via app, normal
PASS api omits missing status
PASS page renders omitted status
PASS download via app, omitted
RESULT PASS (0 failed)
```

Before the runs, that check passed a reference solution and failed empty stubs, a
page that crashes on a missing status, and a broken download. The project tests
passed again when rerun after the sessions: 20 for Claude and 15 for Codex.

The Claude lead reported testing in-process because the narrow test permissions
blocked its HTTP script. It also reported untested null values, and a page crash
when a field other than status is missing.

### Limits

- One run per host on a small fixture does not establish reliability.
- The Claude run does not test installed dispatch. The user's installed plugin was
  0.4.0, which has no Taskforce, and a separate configuration was not signed in.
- The Codex run does not show what Taskforce does when the host itself blocks
  messages between workers.
- Codex could see other personal skills on the machine and used some of them.
- Token counts come from different hosts and models; they are not a comparison.

The test-owned Codex plugin and marketplace were removed. Codex kept two trust
entries for the temporary test folders; without them its configuration matches the
hash taken before testing. Raw logs contain account identifiers and are not
checked in.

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
