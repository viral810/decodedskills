# Guided-development evaluation

Runs scripted conversations in real headless Claude Code sessions against throwaway fixture projects. Needs Linux, Python 3.11+, a signed-in `claude` CLI, and Node 22.13+ for the Node fixtures. It uses your model quota.

```sh
python3 run.py --case walk-the-diff-a --arm baseline --out /tmp/evals/walk-the-diff-a/baseline
python3 run.py --case walk-the-diff-a --arm skill --out /tmp/evals/walk-the-diff-a/skill
```

Turns and criteria are in `cases.json`. Give graders `transcript.md`, `changes.diff`, and `git.txt` under neutral names; `meta.json` and `raw/` reveal the arm.

The `break-the-loop` cases run only as baselines, because that skill is an [unshipped draft](../../research/drafts/break-the-loop.md). Case C did not produce the loop it was meant to. `start-small-a` is baseline only.

Results are in the [validation record](../../validation/guided-development.md).
