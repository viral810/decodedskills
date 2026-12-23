# Next round

Open problems from the 0.7.0 round. Fix or drop them as evidence arrives.

| Item | What we know | Next step |
| --- | --- | --- |
| `start-small` for loose requests | One plain-model run built photos, sharing, and reminders at once instead of a first slice. The evidence of demand is weak | Repeat the `start-small-a` baseline a few times. Build only if it keeps happening |
| [`break-the-loop`](drafts/break-the-loop.md) | Did not clearly beat the plain model. Real loops are hard to stage | Collect real stuck sessions and replay them, or test with a smaller model |
| `walk-the-diff` value | [Failed its stress test](../validation/guided-development.md#stress-test-of-walk-the-diff): it found every hidden problem, but the plain model was preferred in four of six pairs | Decide whether to remove it. Recommendation: remove |
| Codex | None of the new skills was run there | Run the same scenarios in Codex |
| Real users | All users so far were scripted | Watch a few beginners use each skill |
| Reddit | Refused automated access, so it is missing from the research | Read a sample by hand |
| Podcasts | Sam Altman, Michael Truell, and Cat Wu are not covered. Andrew Ng and Y Combinator's Lightcone were only reached through secondary sources | Add when transcripts are available |

## Closed

| Item | Outcome |
| --- | --- |
| Security check before shipping | [Tested and not built](../validation/ship-check.md). A plain question found nearly every planted hole. Reopen if a larger app shows a gap |
