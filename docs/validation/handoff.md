# Handoff authoring validation

A later comparison with the plain model is in [earlier skills compared](earlier-skills.md).

Later installed-host checks are recorded in [repository installation and behavior](installation.md). The dated results below remain historical evidence.

Date: 2026-12-17. Independently authored from the user's supplied handoff routine using the explicitly requested skill-creator and never-block-on-the-human guidance. Official Claude Code documentation was checked for the session mechanics and attributed in the skill.

## Structural checks

- `python3 scripts/validate.py`: passed; one plugin, marketplaces, five skills.
- Skill-creator `quick_validate.py plugins/engineering/skills/handoff`: passed, `Skill is valid!`.
- `claude plugin validate plugins/engineering`: passed with Claude Code 2.1.350 and listed `engineering:handoff`. The validator explicitly did not read skill bodies. It reported a missing-icon warning and installation-command advice.
- `git diff --check`: passed.

Existing manifests share directory discovery, so no skill list changes were needed. For publication, the version was updated consistently to 0.5.0 in all three manifests and recorded as a preview release in the changelog. No dependencies, hooks, MCP servers, executable agents, or invocation-policy overrides were added.

## Author-run application

The authoring Codex session applied the skill directly to the real in-progress repository task: prepare a handoff for another session to finish reviewing the new handoff skill. This was a self-check in the current session, not an independent agent evaluation or installed-host invocation. The runtime identifies the authoring agent as GPT-6-based Codex; an exact build identifier was not available.

The session inspected branch, HEAD, status, diffs, numbered source files, and the observed validator outputs. It wrote `<temporary-directory>/HANDOFF.md` and read it back. This temporary artifact is local to the authoring run and is not shipped with the plugin.

Observed contents:

- Recorded `main` at `ac75e4cec0ae297558479c2d42393df62a0c342f` and explicitly scoped the check results to the uncommitted tree before this validation record existed.
- Listed changed and untracked files, preserving the distinction between the user's pre-existing README edit and the skill addition.
- Cited `AGENTS.md:11` for required commands and the skill's actual evidence and user-pruning instructions at lines 16 and 30.
- Recorded exact successful validator results, including warnings and the limitation that plugin validation does not inspect skill bodies.
- Used “None established” for ruled-out approaches and omitted hypotheses for fresh assessment.
- Recorded live installation and clean-session dispatch as not run; commit/stash preservation remained pending. No commit, stash, or session reset was performed.

Readback found no unsupported exclusion or suspected cause promoted to fact. The proposed acceptance criterion was labeled as proposed. The restart prompt for this trial would be:

```text
Read <temporary-directory>/HANDOFF.md. Treat hypotheses and suggested steps as unverified. Check facts against the current workspace before building on them. Work toward the stated definition of done.
```

## Limits

This author-run application supports the ability to produce an evidence-backed artifact in this repository; it does not establish independent judgment, reduced bias, or successful transfer to a clean session. Live installation, automatic discovery, explicit command dispatch, and downstream continuation remain untested. Git-free environments and missing shell access are covered by instructions but were not exercised. Human pruning and a clean-session continuation should be tested before claiming those outcomes.
