# Next round

Open problems from the 0.7.0 round. Fix or drop them as evidence arrives.

| Item | What we know | Next step |
| --- | --- | --- |
| [`break-the-loop`](drafts/break-the-loop.md) | Did not clearly beat the plain model. Real loops are hard to stage | Collect real stuck sessions and replay them, or test with a smaller model |
| `taskforce` | Never compared with the plain model | Needs a multi-agent setup |
| Codex | None of the new skills was run there | Run the same scenarios in Codex |
| Real users | All users so far were scripted | Watch a few beginners use each skill |
| Reddit | Refused automated access, so it is missing from the research | Read a sample by hand |
| Podcasts | Sam Altman, Michael Truell, and Cat Wu are not covered. Andrew Ng and Y Combinator's Lightcone were only reached through secondary sources | Add when transcripts are available |

## Closed

| Item | Outcome |
| --- | --- |
| Security check before shipping | [Tested and not built](../validation/ship-check.md). A plain question found nearly every planted hole. Reopen if a larger app shows a gap |
| [`walk-the-diff`](drafts/walk-the-diff.md) | [Removed in 0.8.0](../validation/guided-development.md#stress-test-of-walk-the-diff). It found every hidden problem, but the plain model's answers were usually preferred. Reopen if plain answers keep missing problems that appear only after a merge |
| `start-small` for loose requests | [Tested and not built](../validation/start-small.md). Asking too late was a bigger problem than building too much, and one extra sentence in the request fixes that |
| [`prove-it-works`](drafts/prove-it-works.md) and [`pair-with-me`](drafts/pair-with-me.md) | [Removed in 0.9.0](../validation/earlier-skills.md). Neither beat the plain model. Reopen with harder cases, or if a plain request misses defects in real use |
| `rephrase` ambiguity | [Fixed in 0.9.0](../validation/earlier-skills.md#rephrase-revision) |
