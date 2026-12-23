# Changelog

## Unreleased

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
