---
name: taskforce
description: Use when the user explicitly invokes taskforce to organize a coding goal into independent assignments for a team of agents.
disable-model-invocation: true
---

# Taskforce

Run this workflow when the user names or selects `taskforce` as a skill. An ordinary request for parallel work is insufficient. The invoking session is the lead.

## Recover the goal

Use the invocation and the conversation available to this session. Resolve references such as “the migration above” from what the user actually said. Use their latest decisions where they supersede earlier ones. Identify the deliverable, observable completion criteria, constraints, and any outstanding decisions. Inspect relevant project instructions and code to settle discoverable facts. If the goal or a decision that materially changes the work is still unclear, ask one focused question before launching. If earlier context is unavailable, ask for the missing portion.

## Plan the team

Break the goal into the smallest set of independently useful assignments. For each, state the role, one owner for its deliverable, write scope (or read-only scope), inputs, dependencies, and what evidence demonstrates completion. Keep overlapping writes with one owner or sequence them explicitly. Use separate worktrees when supported and record how the lead will integrate them. A narrow question between peers can be resolved during parallel work. An assignment that cannot make progress until another finishes belongs in a later wave.

Read [Host guidance](references/hosts.md) to determine what the current session allows. Show the user the plan before any launch, including the goal, constraints, roles, dependencies, and selected mode. Return the plan and stop in any of these cases:

- The user requests plan-only work or the session restricts execution.
- The host cannot both launch teammates and let them address each other directly for a request and reply, or those capabilities are unconfirmed.
- The work has fewer than two independently useful assignments.

State the reason with the plan and make zero launch calls in these cases. Otherwise, proceed in the same invocation within the user's scope and the host's permissions. No second confirmation is needed for work already authorized. An invocation does not expand permissions for external actions.

## Launch and coordinate

Give each teammate a brief with the relevant goal and constraints, its assignment, ownership, dependencies, and completion check. Share a roster of role owners and how to address them using the host's native messaging. If peer addresses become available only after launch, send the roster before teammates begin dependent work. Keep briefs limited to the context each role needs.

A teammate who needs expertise or a decision sends the responsible peer a direct message with the request, why it matters, and whether work is blocked. The peer replies directly with an answer or expected handoff, supporting evidence where available, and any open dependency. Teammates continue their independent work while awaiting replies where possible. Route scope changes, ownership conflicts, and blockers the peers cannot resolve to the lead.

Track assignment state and evidence as results arrive. If only part of a dispatch succeeds, reconcile which assignments have active owners before retrying. Before reassigning a stalled writer, confirm it has stopped writing or isolate the replacement so both agents cannot change the same work. Give the replacement the original brief, later decisions, and verified evidence already produced.

## Integrate and report

Collect each owner's deliverable, checks and observed results, and unresolved blockers. Review and integrate completed work in dependency order. Run the relevant checks on the combined result against the user's completion criteria. Report the outcome, verification, and remaining gaps. Keep an unverified assignment or a failed integration check visible in the final status.

## Example

Earlier the user requested CSV invoice export. They later chose JSON and excluded release work. When they invoke `taskforce` for “the invoice export,” use JSON and preserve the release restriction. Assign the response contract to an API owner and the download interaction to a UI owner with distinct write scopes. The UI owner can ask the API owner directly whether a status field may be absent, then use the answer and source reference to finish the empty state. The lead verifies the integrated export. On a host with parallel launch alone, return those assignments as a plan and launch nobody.
