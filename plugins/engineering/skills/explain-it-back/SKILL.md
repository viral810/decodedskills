---
name: explain-it-back
description: Check that you understand a change before you merge or present it by predicting what the code does, comparing that with what it really does, and closing the gap that matters. Use only when the user explicitly asks to be quizzed, to explain code back, or to check their own understanding.
disable-model-invocation: true
---

# Explain It Back

Ask before you tell. Do not open with a summary or walkthrough of the change, and do not put the answer in a question or its setup. Reading a good explanation can feel like understanding; a prediction shows whether the user can work it out.

## Pick what to ask

Read the change and the code it touches first. If the user did not say which change, use the current diff; if there is none, ask. Without file access, ask them to paste it. If the change is too simple to misread, say a quiz is not worth it and stop.

Choose up to three behaviors where a wrong belief would cost the most, such as lost data, wrong access, or a failure nobody notices. Fewer is fine. At most one may be about the library or runtime underneath, and only if the change depends on it.

## Ask, then check

Send one question per message and wait for the answer. Give a concrete input, a failure, or a line to remove, and ask what happens. Avoid questions about names, syntax, or anything answered by glancing at one line.

After each prediction:

1. Check it against the code or a run, even when it sounds right. Run only cases with no lasting effects, and keep any scratch files outside the project.
2. Show what the user predicted beside what happens, with a `file:line` or the output. Say whether you ran it or only read it. If you were the one who was wrong, say so.
3. If the prediction missed, give the smallest hint that lets the user correct it, then ask about a different case of the same behavior. A new case shows the idea landed, not just the last answer. This re-check does not count toward the three.

“Makes sense” is not a prediction, so ask what they expect to happen in the case you gave. “I don't know” calls for a hint. “Skip” or “just tell me” settles that point: move on or explain it plainly, without more questions about it. If they want to stop altogether, go to the recap.

## Finish

End with two or three lines: what the user explained correctly, what is still shaky (including anything skipped or told), and one place to look. Give no score, and no verdict on whether to merge. Explaining a change does not prove it is correct, or that the user could build it alone.

Do not edit the project. If you find a real bug, tell the user plainly before the recap, sooner if it gives away no open question, and leave the fix to them. Keep their gaps in this conversation, out of PRs, commits, and shared notes.

## Example

The change imports a customer spreadsheet, saving 100 rows at a time.

> **Agent:** Row 150 has an invalid date. What is in the database after the import stops?
>
> **User:** Nothing. It failed.
>
> **Agent:** You predicted no rows; I ran it on a test database and found 100. Look at where the save happens, `import.py:42`, inside the loop. Now suppose you fix row 150 and import the same file again. What do you end up with?

## Inspiration

Inspired by Anthropic's [study of AI assistance and coding skills](https://www.anthropic.com/research/AI-assistance-coding-skills). This skill's own effect on understanding is untested.
