# Engineering

Original engineering skills for agentic software development.

Version 0.7.0 is a preview release. Earlier installed-host checks cover five workflows in Codex and Claude; Taskforce has its own [validation record](../../docs/validation/taskforce.md), and so do the [three skills added in 0.7.0](../../docs/validation/guided-development.md). Other agents, including Cursor, can [install the same skills](../../README.md#other-agents) but are not tested. See the [compatibility matrix](../../docs/compatibility.md) for exact versions, routes, and limits.

Install from Claude Code with `/plugin marketplace add viral810/decodedskills`, then `/plugin install engineering@decodedskills`. In a terminal, use `claude plugin marketplace add viral810/decodedskills` followed by `claude plugin install engineering@decodedskills`.

## Skills

| Skill | Use it when |
| --- | --- |
| [pr-description](skills/pr-description/SKILL.md) | Drafting or updating a PR/MR description that explains why, includes recorded insights, and describes existing evidence. |
| [prove-it-works](skills/prove-it-works/SKILL.md) | Checking implemented behavior before declaring completion, with observed results and explicit evidence gaps. |
| [pair-with-me](skills/pair-with-me/SKILL.md) | Pairing on an engineering decision with independent scrutiny, alternatives, focused experiments, and justified agreement. |
| [rephrase](skills/rephrase/README.md) | Explicitly rewriting an informal prompt with accurate terminology from its domain, ready to copy without executing it. |
| [handoff](skills/handoff/SKILL.md) | Preparing an evidence-backed file for a fresh session without carrying over the current conversation's assumptions. |
| [taskforce](skills/taskforce/SKILL.md) | Organizing a coding goal into independent assignments for teammates who message each other directly or through lead relay. |
| [walk-the-diff](skills/walk-the-diff/SKILL.md) | Deciding whether to accept a change that is large or unfamiliar. |
| [explain-it-back](skills/explain-it-back/SKILL.md) | Explicitly checking that you understand a change before you merge or present it. |
| [let-me-try](skills/let-me-try/SKILL.md) | Explicitly choosing to write the key part yourself, with hints. |

## Usage

After loading the plugin, ask your agent:

- “Use pr-description to draft a description for this branch against develop.”
- “Use pr-description to update PR 42’s description.”
- “Use prove-it-works to verify this retry fix before I open a PR.”
- “Use prove-it-works to check the generated export and report anything you cannot verify.”
- “Use pair-with-me to assess whether this retry design needs a distributed lock.”
- “What did it change? Can I commit this?” (`walk-the-diff` can start by itself here.)
- `/engineering:explain-it-back` I merge this diff in ten minutes.
- `/engineering:let-me-try` I want to learn SQL joins while we build this report.
- “Use handoff to write HANDOFF.md so a fresh session can investigate this failure without inheriting our suspected cause.”

See the [rephrase README](skills/rephrase/README.md) for all eight usage examples. Explicitly invoke `$engineering:rephrase` in Codex or `/engineering:rephrase` in Claude Code, followed by the prompt to rewrite. It returns a single copyable prompt and stops. It works across domains, preserves the user's requirements, and asks for clarification when choosing a technical term would change the meaning. No particular tool or service is required.

Automatic invocation is disabled through Codex's `agents/openai.yaml` policy and the `disable-model-invocation` frontmatter used by compatible hosts. Other hosts must honor an equivalent setting to enforce explicit-only discovery; the skill also instructs the model to require intentional invocation. See its [validation record](../../docs/validation/rephrase.md) for the limits of current checks.

Drafting leaves remote descriptions untouched. Explicitly requesting publication authorizes the requested description update; it does not authorize commits, pushes, or merges. Host tools must be available for publication.

The skill follows the repository’s applicable template. It investigates linked tickets and supporting references, then commit history, and asks when intent remains unclear. Implementation insights come only from recorded discoveries. Missing evidence is flagged without blocking the draft.

Verification and screenshot capture are separate work. This skill reuses existing evidence and can add explanatory diagrams; it does not run checks or capture screenshots.

`prove-it-works` performs that verification work using available repository and host tools. It chooses checks for the intended behavior, executes accessible checks, and reports observed results and gaps. It requires no particular CLI or service and does not install tools automatically. Missing runtime access limits the verdict; packaging validation alone does not establish working installation. Its evidence can inform `pr-description`, but neither skill automatically invokes the other.

Install from the `decodedskills` marketplace as `engineering@decodedskills`. See the [repository README](../../README.md) for host-specific commands and [compatibility notes](../../docs/compatibility.md) for validation limits.

`pair-with-me` examines the problem framing and system constraints, investigates consequential uncertainties, and recommends an option based on evidence. It can challenge the proposal or agree with it; it leaves unresolved product priorities to the owner. It uses available tools without requiring a separate agent or service. See its [research](skills/pair-with-me/references/research.md) and [validation record](../../docs/validation/pair-with-me.md), including the limits of the author-run evaluation. A pairing request alone does not authorize implementation or publication.

`handoff` writes and checks a short file with the goal, constraints, verified facts, workspace state, supported exclusions, optional hypotheses, and a suggested next step. Edit out assumptions you want reconsidered, preserve code in Git, then start a fresh session with the supplied prompt. It does not commit, stash, or clear the session automatically. File tools are required; Git and shell tools improve the evidence but are optional with explicit gaps. See its [validation record](../../docs/validation/handoff.md).

Invoke `taskforce` with `$engineering:taskforce` in Codex, `/engineering:taskforce` in Claude Code, or by explicitly naming the skill on another host. Try this request.

> $engineering:taskforce Implement the JSON invoice export we discussed. Keep the existing CSV endpoint. Use at most two workers. Verify that a missing status renders as “Unknown” and that CSV still works. No release.

The lead shows the plan before dispatch and checks the combined result. Workers use direct replies when available. Otherwise the lead passes questions and answers between workers, using later assignments for hosts that only return final results. Add “plan only” to stop before launch. The skill also stops at a plan if execution is restricted, dispatch or result collection is unavailable, or the work cannot justify two independent assignments. See [host guidance](skills/taskforce/references/hosts.md).

`explain-it-back` and `let-me-try` are explicit-only, through the same settings as `rephrase`, because only you know when you want to practise. Asking for them in plain language does not load them: use `/engineering:<name>` in Claude Code or `$engineering:<name>` in Codex. Say “just tell me” to get an answer instead of another question, or “just finish it” to have `let-me-try` complete the work. `walk-the-diff` never edits, stages, or commits.

To add skills, follow the [contribution guide](../../CONTRIBUTING.md).
