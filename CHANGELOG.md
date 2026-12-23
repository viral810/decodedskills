# Changelog

## 0.10.0 — 2026-12-23 (preview)

- Bring back `pair-with-me`, rewritten. It puts the best version of each option through the same real cases and names the priority that decides. On projects its author had not seen, it was preferred to the plain model in five of six comparisons.
- Add evaluation cases for design decisions and for `taskforce`, and let the harness check hidden acceptance tests.

## 0.9.0 — 2026-12-23 (preview)

- Remove `prove-it-works` and `pair-with-me`, which did not beat the plain model. The README suggests plain requests instead, and the text of both is kept as drafts.
- `rephrase` no longer hides ambiguity behind a vague phrase. When one meaning is likelier, it rewrites and offers a replacement line; otherwise it asks.
- Compare four earlier skills with the plain model. `handoff` did better, `pr-description` barely met the bar, and `prove-it-works` and `rephrase` did not. No skill was changed.
- Test whether a `start-small` skill is needed for loose app requests. None was added; the README now suggests a sentence that makes the agent ask its most important question before building.

## 0.8.0 — 2026-12-23 (preview)

- Remove `walk-the-diff`. In a stress test on two large changes it found every hidden problem, but the plain model was preferred in four of six comparisons. Ask “What did it change, and can I commit it?” instead. The text is kept as a draft.
- Keep read-only evaluation sessions from changing Git branches.
- Test whether a pre-launch security skill is needed. A plain question found nearly every planted hole in two small apps, so none was added; the README now suggests that question.
- Correct the usage examples for `explain-it-back` and `let-me-try`: they need an explicit command, because plain language does not load explicit-only skills.
- Reject comment-only skill descriptions in repository validation, and isolate evaluation fixtures from the host's Git hooks and signing settings.

## 0.7.0 — 2026-12-23 (preview)

- Add `explain-it-back`, an explicit-only skill that checks your understanding of a change by comparing your predictions with what the code does.
- Add `let-me-try`, an explicit-only skill that does the setup, leaves you the key piece to write, and gives hints instead of answers.
- Add `walk-the-diff` to show unrequested changes, weakened tests, and the few places worth reading before you accept a change.
- Publish the pain-point research behind these skills, a repeatable evaluation, and a list of open problems. A fourth skill, `break-the-loop`, did not clearly beat the plain model and is kept as an unshipped draft.
- Describe a light workflow across all nine skills, including when to use none of them.
- Reject skill descriptions that are not valid plain YAML in repository validation.
- Drop official Cursor support and its verification steps. Cursor users can install the skills through the same general route as other Agent Skills clients; the `.cursor-plugin` manifests stay so repository import remains possible.

## 0.6.1 — 2026-12-22 (preview)

- Document repository installation separately by host, route, and package revision; correct the namespaced Codex invocation for packaged skills.
- Add a disposable Git fixture and fixed requests for installation and behavior smoke checks, including a known failing implementation and explicit-only rewrite cases.
- Record installed-host evidence and authentication gaps without treating structural validation as proof of working behavior.
- Let the Taskforce lead relay worker questions and answers, including staged handoffs on hosts that only return final results. Tighten assignment prompts and verify integrated behavior.
- Skip Cursor verification for this preview at the user's request; keep its support status unverified.

## 0.6.0 — 2026-12-19 (preview)

- Add `taskforce` to plan independent coding assignments from the current session and launch teams on hosts with native peer messaging. Includes an explicit plan-only mode and a planning fallback for delegation-only hosts.

## 0.5.0 — 2026-12-17 (preview)

- Add `handoff` for short, checked, evidence-backed files that users can edit before continuing in a fresh session. Include portable restart guidance and explicit limits on inherited assumptions and session isolation.

## 0.4.0 — 2026-12-16 (preview)

- Add `rephrase`, an explicit-only skill that rewrites informal prompts using accurate domain terminology while preserving intent and returning a copyable prompt without executing it.
- Include a dedicated `rephrase` README with eight cross-domain usage examples and a separately recorded behavioral trial. Installed-host discovery and command dispatch remain untested.

- Add `pair-with-me` for evidence-driven pairing, consequential challenges, alternatives, experiments, and justified agreement, with attributed research and author-run evaluation records.

## 0.3.0 — 2026-11-20 (preview)

- Add `prove-it-works` for behavior-focused verification and evidence reports, independently authored with attribution to pstack's verification principle.

## 0.2.0 — 2026-11-20 (preview)

- Add `pr-description` for concise PR/MR descriptions grounded in intent, recorded insights, and existing evidence.

- Move the initial scaffold into an independently installable `engineering` plugin.

- Initial plugin scaffold, shared skill directory, contribution template, and repository validation.
