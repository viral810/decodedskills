---
name: handoff
description: Write a short, evidence-backed handoff file for a fresh agent session when work must continue without inheriting the current conversation's assumptions.
---

# Handoff

Create `HANDOFF.md`, or the user's chosen path, for a session that has none of this conversation. The deliverable is an inspectable file and a clean-session opening prompt. A handoff request alone does not authorize continuing implementation, committing, stashing, or resetting the session.

## Write and check the file

Use the conversation to recover the user's goal and constraints, then inspect the actual workspace. With Git available, check the branch, HEAD, status (including untracked files), and relevant diffs. Separate pre-existing changes from this task's changes when ownership is known; otherwise say it is unknown. Without Git or shell access, use available file tools and name the missing evidence.

Keep only information needed to resume:

- **Goal and definition of done:** the requested outcome and observable acceptance criteria, such as an exact command and expected result. Label any proposed criterion that the user has not established.
- **Hard constraints:** user requirements and applicable repository rules, with their source. Separate these from the previous session's preferences.
- **Verified facts:** each with a current `file:line` reference or a command, working directory, and concise observed output. Include symptoms and reproduction steps; do not present a suspected cause as a fact.
- **Current state:** branch and HEAD, relevant changed and untracked files, and checks that passed, failed, or were not run. Tie results to the revision or working state tested. Distinguish a product failure from an unavailable tool or environment.
- **Ruled out:** include an item only when evidence excludes it under stated conditions. A failed attempt alone does not rule out an approach.
- **Unverified hypotheses:** optional, explicitly labeled, and kept separate from facts. Omit them when the user wants the cause or design reconsidered from scratch.
- **Suggested next step:** a small action tied to the acceptance criterion or an unresolved observation; label it as a suggestion.

Omit chronology, repeated attempts, unsupported conclusions, and decision stories that anchor the next session. Keep evidence excerpts short; link larger artifacts rather than pasting logs. Never copy credentials into the file. Use “unknown” or “not run” instead of filling gaps with guesses.

Read the written file back. Check that its references resolve and that each factual claim matches its evidence. Reuse recorded check results only with their tested state and limitations; do not imply they were rerun. Run a focused, permitted check if needed to support a consequential claim, without turning handoff preparation into a new investigation. Remove unsupported assertions or move useful possibilities into the hypothesis section. Do not call this self-check an independent review or proof that the handoff is free of bias.

## Let the user prune assumptions

Deliver the file without waiting for permission to draft it. Tell the user to edit it before the next session: remove hypotheses they want examined fresh, remove exclusions they distrust, and remove rationale for decisions they want reopened. Retain the symptom, reproduction, goal, and constraints. The writing session cannot perform that independent judgment on the user's behalf.

Before switching, recommend preserving code with a commit or stash suited to the user's workflow, accounting for untracked files. Do this only if already authorized, and verify and record the resulting state. Otherwise leave the workspace intact and report that preservation remains pending. If Git is unavailable, identify the saved files or snapshot the next session needs. Do not discard work to obtain a clean tree.

## Start with the reviewed file

Give a copyable opening prompt using the actual path:

```text
Read HANDOFF.md. Treat hypotheses and suggested steps as unverified. Check facts against the current workspace before building on them. Work toward the stated definition of done.
```

For Claude Code, suggest `/clear old-name` to name the session being left, or start a new `claude` without resume options. For other hosts, use their documented fresh-session action; if unknown, say to open a new chat and point it at the file. Do not clear the current conversation automatically.

Choose session tools by goal. Compaction reduces history to a summary; resume and branch retain prior conversation context. They do not provide the deliberate selection of inherited assumptions that a reviewed handoff file does. Rewind can undo a detour; a fresh session is useful when repeated corrections have not changed the approach. Fresh sessions still load applicable project instructions, memory, and workspace files, so the handoff is not their only input.

For an independent review, open a separate session against the handoff or specification and ask for findings that affect correctness, skipping style. Do not promise that a particular review command provides isolation unless the host documents it. After use, the user may remove or move the handoff. Put enduring project guidance in the host's project instruction file, such as `AGENTS.md` or `CLAUDE.md`, rather than carrying temporary state forward indefinitely.

## Attribution

Independently authored from the user's handoff routine. Claude Code's [best practices](https://code.claude.com/docs/en/best-practices.md) describe building from a written specification in a fresh session; its [session guide](https://code.claude.com/docs/en/sessions.md), [checkpointing guide](https://code.claude.com/docs/en/checkpointing.md), and [context guide](https://code.claude.com/docs/en/context-window.md) document the session mechanics referenced here. These mechanics support the workflow; they do not establish that a file eliminates bias.
