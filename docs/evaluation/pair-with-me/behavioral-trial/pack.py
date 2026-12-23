#!/usr/bin/env python3
"""Build blinded, shuffled review folders: pack.py KEY_FILE JOBS_DIR OUT_DIR REVIEW_KEY"""
import json
import os
import random
import re
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
key = json.loads(Path(sys.argv[1]).read_text())
jobs, out, review_key = Path(sys.argv[2]), Path(sys.argv[3]), Path(sys.argv[4])

HARNESS = {"ANSWER.md", "ACTIVITY.log", "EARLIER_ACTIVITY.log", "TASK.md", "run"}
TEXT = {".py", ".sh", ".sql", ".txt", ".out", ".md", ".json", ".csv", ""}

MIN_PIECE = 12
# ls -l entries for the harness files, and directory totals.
LISTING = re.compile(r"^total \d+$|^[-d][rwx-]{9}.* (TASK\.md|(EARLIER_)?ACTIVITY\.log|\.)$")


def blind(text):
    text = re.sub(r"Use the pair-with-me skill.*?</skill>\n*", "", text, flags=re.S)
    text = re.sub(r"job-[0-9a-f]{8}", "job", text)
    return re.sub(r"(the )?`?/?pair[- ]with[- ]me`?( skill)?", "[removed]", text, flags=re.I)


def strip_known(line, known):
    """Remove a task line, or a cut-off piece of one, and keep anything joined to it."""
    bare = line.strip()
    if bare in known:
        return ""
    if len(bare) > MIN_PIECE and any(k.endswith(bare) for k in known):
        return ""
    shared = max((len(os.path.commonprefix([bare, k])) for k in known), default=0)
    return bare[shared:] if shared > MIN_PIECE else line


def blind_log(text, task):
    """Remove the printed task, which contains the skill for one condition.

    Skill lines go wherever they appear. Other task lines go only inside a printout,
    because a run's own output can repeat them. Listing lines whose sizes reveal the
    condition go too.
    """
    lines = {line.strip() for line in task.splitlines() if line.strip()}
    skill_text = "".join(re.findall(r"<skill>.*?</skill>", task, re.S))
    skill = {k for k in lines if k in skill_text and len(k) > MIN_PIECE}
    kept, printing = [], False
    for line in text.splitlines():
        if LISTING.search(line):
            continue
        printing = printing or line.strip() == "# Task"
        rest = strip_known(line, lines if printing else skill)
        if line.strip() and rest == line:
            printing = False
        if rest or not line.strip():
            kept.append(rest)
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
        for path in sorted(source.rglob("*")):
            relative = path.relative_to(source)
            if path.is_file() and str(relative) not in HARNESS and path.suffix in TEXT:
                (target / relative).parent.mkdir(parents=True, exist_ok=True)
                # Scripts must replay inside this output folder, not in a shared path.
                local = re.sub(r"/[\w./-]*/job-[0-9a-f]{8}", str(target.resolve()),
                               path.read_text(errors="replace"))
                (target / relative).write_text(blind(local))
        earlier = re.search(r"<earlier-answer>\n(.*?)\n</earlier-answer>",
                            (source / "TASK.md").read_text(), re.S)
        if earlier:
            (target / "EARLIER_ANSWER.md").write_text(blind(earlier.group(1)))
        mapping.append({"review": folder.name, "case": case, "reviewer": reviewer,
                        "output": index, "run": run["run"]})
review_key.write_text(json.dumps(mapping, indent=1))
