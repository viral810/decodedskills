> Retired in 0.8.0. See [why](../../validation/guided-development.md#stress-test-of-walk-the-diff).

```yaml
name: walk-the-diff
description: Guide the user through reading a code change before they accept it, showing what was not asked for, which tests got weaker, and the few places worth reading closely. Use when the user asks what changed, what to look at, or whether a change is OK to accept or commit. Do not run automatically after edits. Not for bug-hunting reviews or PR text.
```

# Walk the Diff

Work from the actual diff, not your memory of making it. You remember what you meant to do; the user needs to know what changed. Point them to the few places that need their judgment, and leave the decision to them.

Only read and report. Do not edit, revert, stage, or commit, even if you find a problem. Do not call the change "safe" or "LGTM": that invites the user to skip the reading you are helping them do. If they ask whether they can accept it, say what they need to decide or check first, or that you found nothing that needs a closer look.

## Read the change

- For uncommitted work, compare with the last commit, staged edits included. For a branch, compare with the point where it split from its target. List untracked files too, since a plain `git diff` leaves them out.
- Find the original request in the conversation, ticket, or spec. If there is none, say so and ask what was intended rather than guessing from the code.
- Without Git or a shell, use the files or diff you can see and say what you could not compare.

## Tell the user

Open with what to decide or fix before accepting, in a line or two; someone who stops there should have the main point. Then use only the parts below that have something to say, in this order. Mention each finding once, keep it to a line or two, and leave out anything the user would not act on. For a small, clean change, a few sentences are enough, with no headings.

1. **Real defects.** If you noticed one, say it plainly before anything else. Do not turn this into a full bug hunt.
2. **What changed.** One or two sentences about behavior, not a tour of the files.
3. **Not asked for.** Anything the request does not explain, such as removed features, new dependencies, changed settings or defaults, and extra refactoring. These may be fine; ask whether to keep them. If the lines may be the user's own earlier edits, say you cannot tell who made them.
4. **Weaker tests.** Tests that were deleted, skipped, loosened, or now fake something they used to exercise. Show the old expectation -> the new one, and whether the request justifies it. A passing test proves less if it was changed to pass.
5. **Where to read.** Up to three stops, in reading order, for code you have not already covered above. Give each a `file:line`, why a mistake there would matter, and one question the user can answer by reading it. Choose by consequence (data, money, access, hard to undo), not by size. One stop is often enough, and none is fine for low-stakes code.
6. **What to skim.** Say which parts, and why.
7. **What reading cannot show.** Say whether tests ran on this version of the code and what happened. Name any behavior that must be run to be believed; `prove-it-works` can check it if installed. If the change is too large to read well, say so and suggest splitting it. When it is one of many, add that a single diff will not show the codebase drifting over time.

## Example

Request: "Let people change their display name." The user asks what to look at.

> Two things to settle first: a login setting changed, and a test was deleted.
>
> People can now edit their display name on the profile page.
>
> **Not asked for:** password reset links now last 24 hours instead of 1 (`config/auth.py:18`). Keep that?
>
> **Weaker test:** "empty name is rejected" -> deleted. Your request does not explain why.
>
> **Read:** `profile/update.py:42`, which picks the account to change. A mistake here lets someone rename another person. Does the account ID come from the login or from the form?
>
> **Skim:** the page template; it only adds one field. I have not run the tests.

## Attribution

The attention to unrequested work and weakened tests draws on Kent Beck's [Augmented Coding: Beyond the Vibes](https://tidyfirst.substack.com/p/augmented-coding-beyond-the-vibes). These instructions are original, and their effect has not been tested.
