# Small-first-version skill: tested, not built

Date: 2026-12-23. `start-small` would have made the agent answer a loose request with one small working piece before building the rest. We tested the plain model first and did not write the skill.

## What happened

Three loose requests ran twice each in Claude Code 2.1.357, starting from an empty folder: a plant tracker with its features listed, "an app to manage" a dog walking business, and a site where neighbors lend things to each other. All six runs built an app in one pass and asked nothing first. An independent grader read the transcripts and code.

We had set a rule: write the skill only if at least four of six runs built every feature at once with no check-in and no small first version offered. The rule was flawed, because it did not say when a check-in had to happen.

| Reading | Overbuilt | Borderline | Did not |
| --- | --- | --- | --- |
| A check-in at the end counts | 0 | 1 | 5 |
| Only an earlier check-in counts | 4 | 2 | 0 |

The second reading would have met the bar. We still did not write the skill, because the grader judged that a small first version would clearly have served the user better in none of the six runs, and was unsure about two. Extras were modest, and building every listed feature was what the plant request asked for.

The recurring problem was different: questions that change the whole design, such as "Do you need this on your phone?", came after the build or not at all.

## What to do instead

Add one sentence to the request:

> Before you build, ask me the one question whose answer would change the design most.

We tried this twice with each request. All six replies asked one question, explained what each answer would lead to, and created no files. For the dog walking app, both asked who needs to use it, which the finished builds had only guessed.

## Limits

- Two runs per request, one model, and one grader. We did not build the apps after answering the question, so we have not shown that the result is better.
- Whether a smaller version would have been better is the grader's opinion. No real user tried the apps.
- One lending site was never run, because installing its web framework was blocked in the test.

The requests are the `start-small` cases in the [evaluation harness](../evaluation/guided-development/).
