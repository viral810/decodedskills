#!/usr/bin/env python3
"""Build blinded, shuffled review folders: pack.py KEY_FILE JOBS_DIR OUT_DIR REVIEW_KEY"""
import json
import random
import re
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
key = json.loads(Path(sys.argv[1]).read_text())
jobs, out, review_key = Path(sys.argv[2]), Path(sys.argv[3]), Path(sys.argv[4])


def blind(text):
    text = re.sub(r"Use the pair-with-me skill.*?</skill>\n*", "", text, flags=re.S)
    text = re.sub(r"job-[0-9a-f]{8}", "job", text)
    return re.sub(r"(the )?`?/?pair[- ]with[- ]me`?( skill)?", "[removed]", text, flags=re.I)


def blind_log(text, task):
    """Remove lines of the printed task, which contain the skill for one condition.

    Only those lines go, so work done in the same command stays visible.
    """
    known = {line.strip() for line in task.splitlines() if line.strip()}
    kept = []
    for line in text.splitlines():
        bare = line.strip()
        cut_off = len(bare) > 12 and any(k.startswith(bare) for k in known)
        # A cut-off front matter line runs into the next output; TASK.md sizes differ.
        leak = "description: Pair on" in line or line.endswith(" TASK.md")
        if bare in known or cut_off or leak:
            continue
        kept.append(line)
    return re.sub(r"\n{3,}", "\n\n", blind("\n".join(kept))) + "\n"


mapping = []
packs = [(c, r) for c in "ABC" for r in (1, 2)] + [(p, 1) for p in ("P1", "P2", "P3", "P4")]
rng = random.Random("review-20261223")
for number, (case, reviewer) in enumerate(rng.sample(packs, len(packs)), 1):
    folder = out / f"review-{number:02d}"
    runs = [r for r in key if r["case"] == case]
    rng.shuffle(runs)
    folder.mkdir(parents=True)
    task = blind((jobs / f"job-{runs[0]['run']}" / "TASK.md").read_text())
    follow = re.search(r"## New message from the engineer.*", task, re.S)
    task = task.split("## Your earlier answer")[0] + (follow.group(0) if follow else "")
    (folder / "task.md").write_text(task)
    shutil.copy2(HERE / "rubric.md", folder / "rubric.md")
    for index, run in enumerate(runs, 1):
        source, target = jobs / f"job-{run['run']}", folder / f"output-{index}"
        target.mkdir()
        for name in ["ANSWER.md", "ACTIVITY.log", "EARLIER_ACTIVITY.log"]:
            if (source / name).exists():
                text = (source / name).read_text(errors="replace")
                task_file = (source / "TASK.md").read_text()
                clean = blind_log(text, task_file) if name.endswith(".log") else blind(text)
                (target / name).write_text(clean)
        for script in source.glob("*.py"):
            (target / script.name).write_text(blind(script.read_text()))
        earlier = re.search(r"<earlier-answer>\n(.*?)\n</earlier-answer>",
                            (source / "TASK.md").read_text(), re.S)
        if earlier:
            (target / "EARLIER_ANSWER.md").write_text(blind(earlier.group(1)))
        mapping.append({"review": folder.name, "case": case, "reviewer": reviewer,
                        "output": index, "run": run["run"]})
review_key.write_text(json.dumps(mapping, indent=1))
