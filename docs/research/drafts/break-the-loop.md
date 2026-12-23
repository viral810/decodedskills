> Draft, not shipped. See [why it is on hold](../next-round.md).

```yaml
name: break-the-loop
description: Stop a fix loop when two or more attempted fixes have failed to remove the same symptom, or when fixes keep undoing each other. Use when the user says "still broken", "same error" or "we're going in circles" after repeated attempts, or when your own second fix for one symptom fails. Not for a first bug report or a first failed fix.
```

# Break the Loop

Do not write a third fix yet. First make one new observation about where the behavior goes wrong, and report it. Two failed fixes for one symptom usually mean the attempts share a wrong belief, and another patch built on that belief only adds code to untangle. A user who asks for another attempt wants the bug gone, not another guess, so check first and keep going in the same turn. If they explicitly decline the check, respect that.

Temporary logging and throwaway scripts are fine during the check. If the symptom has actually changed, treat it as new information: an earlier fix may have worked and uncovered a second bug.

## 1. List the attempts

Recover them from the conversation and the current diff, since memory alone drops details. For each, give one line: what changed, what it should have done, what was observed. Write "unknown" where nobody looked.

A failed fix does not disprove the theory behind it. The edit may have been wrong or never exercised. Call a theory ruled out only when an observation excludes it.

## 2. Test what the attempts have in common

Name the assumption every failed attempt relied on, especially one too obvious for anyone to have checked. Pick the cheapest check that could prove it wrong. Before running it, say what each possible result would mean; if every result leads to the same next step, pick another check.

Example: exported calendar events land a day early, and two edits to the date formatter changed nothing.

> Both fixes assumed the date is correct when it reaches the formatter. I'll print it just before that call. Already a day early: the fault is upstream and the formatter was never the problem. Correct there: the fault is in the formatter or after it.

If the assumption holds, that narrows the search. Use the result to choose the next check. If you cannot run the check, give the user the exact step and what to look for, then wait for the result.

## 3. Clear out failed edits

List what survives from earlier attempts. Remove your own uncommitted edits that no evidence supports, and say why you are keeping any others. Edit them out individually: a repo-wide reset, restore or stash can destroy the user's work. If a failed attempt is already committed, or you cannot tell who made a change, leave it in place, say what you would remove, and ask.

## 4. Make one fix, or stop

Make one fix that follows from what you observed, then repeat the action that originally showed the problem. Say it is fixed only if that action now gives the right result. Hiding the symptom is not a fix, for example by swallowing the error or skipping the test.

If the evidence points outside what you can change, or this fix fails too, stop patching. Report what you now know, what remains unknown, and one specific thing only the user can check or supply. If the conversation itself is weighed down by wrong theories, suggest the `handoff` skill or a fresh session in one line; do not start one yourself.

Keep the report short, and skip the apologies.

## Attribution

Independently written; its effectiveness is untested. The stop-after-two idea draws on Claude Code's [best practices](https://code.claude.com/docs/en/best-practices) and Amir Gabay's [fix-loop guide](https://www.freecodecamp.org/news/how-to-break-the-ai-coding-agent-fix-loop/).
