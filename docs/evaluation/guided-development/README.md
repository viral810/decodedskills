# Guided-development evaluation

Runs scripted conversations in real headless Claude Code sessions against throwaway fixture projects. Needs Linux, Python 3.11+, a signed-in `claude` CLI, and Node 22.13+ for the Node fixtures. It uses your model quota.

```sh
python3 run.py --case walk-the-diff-a --arm baseline --out /tmp/evals/walk-the-diff-a/baseline
python3 run.py --case walk-the-diff-a --arm skill --out /tmp/evals/walk-the-diff-a/skill
```

Turns and criteria are in `cases.json`. Give graders `transcript.md`, `changes.diff`, and `git.txt` under neutral names; `meta.json` and `raw/` reveal the arm.

The `break-the-loop` cases run only as baselines, because that skill is an [unshipped draft](../../research/drafts/break-the-loop.md). Case C did not produce the loop it was meant to. `start-small-a` is baseline only.

`walk-the-diff-c` and `-d` are large, messy changes with several problems buried in mostly mechanical work. Files can be edited there, but the shell is limited to reads and the test command.

The `ship-check` cases are read-only security reviews of apps with planted holes; all keys in them are invented. They have two extra arms: `baseline-asked` asks directly whether the app is secure, and `builtin` runs Claude Code's `/security-review`. No skill was built, so there is no `skill` arm; see the [results](../../validation/ship-check.md).

Other results are in the [validation record](../../validation/guided-development.md).
