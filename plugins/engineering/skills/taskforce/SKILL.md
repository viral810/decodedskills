---
name: taskforce
description: Use when the user explicitly invokes taskforce to organize a coding goal into independent assignments for a team of agents.
disable-model-invocation: true
---

# Taskforce

Run only on explicit invocation. Reviewing this skill or requesting parallel work alone doesn't invoke it. The current session leads.

## Plan before dispatch

Resolve references from the conversation. Preserve the latest user decisions and exclusions. Check project guidance and targeted source. Ask one focused question only if missing context materially changes the work.

Map observable checks to owners. Combine coupled edits and defer blocked tasks. Default to two independent workers who can progress now. Add another only for time savings or independent evidence worth the overhead. Respect limits, reassess each wave and keep small follow-ups local.

Choose by confirmed session capabilities. Read [host guidance](references/hosts.md) only if uncertain.

- **Direct** — peers can exchange replies. Share addresses before dependent work.
- **Lead relay** — only the lead can reliably exchange messages with workers. Route both directions.
- **Batch relay** — only final results return. Collect partial work and questions, then pass answers into dependent briefs or finish locally.

Show goal, constraints, mode and one line per owner covering output, scope, dependency and proof. Stop with the plan and reason if the user requested planning only, execution is restricted, launch or result collection is unconfirmed, or fewer than two assignments justify dispatch. Otherwise proceed now within authorization. Never infer publishing permission.

## Dispatch

Use disjoint scopes and separate worktrees when supported. Record worker IDs and integration order. Prefer fresh context. Fill this brief with source pointers instead of replaying history.

> Own [outcome]. Scope [writable paths or read-only]. Honor [constraints and interface]. Start at [inputs]. Verify [behavior] with [check]. Route questions and sourced replies with matching IDs via [peer IDs or lead]. Escalate scope conflicts to the lead. Continue independent work. In batch relay or when the host requires you to finish before resuming, return partial work and open questions without waiting. Don't delegate. Report changes or patch reference, observed checks and gaps. Skip routine updates and full logs.

## Route decisions

> UI-7 → API | Can status be missing? Empty state blocked.
>
> API → UI-7 | Yes per schema.json#/Invoice. Test omission.

For relay, track question ID, requester, owner and state. Combine duplicates. Answer from current evidence or forward once to the owner. Return the attributed answer, evidence and uncertainty to affected workers. Close only after delivery or local resolution. On delivery failure switch to an available relay and reconcile pending questions.

Break cycles and conflicts against the shared contract. Name one decision owner. Escalate unresolved product choices to the user. Invalidate stale answers and recheck affected work. After partial dispatch or stalls, reconcile active owners before retrying. Stop or isolate the old writer before replacement. Pass only the brief, decisions and verified progress.

## Integrate

Review and integrate changes in dependency order. Resolve blockers and run combined checks across interfaces. Return only failing cases to their owner with a reproducer. If failure repeats without new evidence, investigate locally or report the blocker. Report observed results against user criteria and flag failed or unverified work even when workers claim success.
