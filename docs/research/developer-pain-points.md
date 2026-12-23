# Developer pain points with coding agents

Research snapshot from 2026-12-23. It records why the engineering plugin's skills target the problems they do, and which problems we chose not to turn into skills. The audience is beginner, amateur and intermediate developers who already use a coding agent.

## Method and limits

Six passes gathered material separately: Hacker News, developer forums (Cursor forum, dev.to, Lobsters), practitioner blogs, studies and surveys, existing skill collections, and podcast interviews. We re-fetched the pages behind the catalog's quotes and figures. A matching quote shows that someone said it, not that it is true or common.

- **Not a measure of prevalence.** Posts were found by keyword, and people post when things go wrong. The ranking is our judgment, not a frequency count.
- **Reddit is not covered.** It refused automated access and we did not work around that. Several communities where beginners post are therefore missing.
- **Beginners are under-represented.** Hacker News and Lobsters skew experienced. Much of the beginner evidence comes from teachers and senior developers describing beginners.
- **The lanes overlap.** Blogs, forums and podcasts often discuss the same studies and quote each other.
- **Model behavior changes quickly.** Many complaints concern one model or release.
- **No source tested these skills.** The studies support the problems. They do not show that a skill file solves them.

**Strength** means: *strong*, firsthand reports in several lanes plus a controlled study; *moderate*, firsthand reports in several lanes; *weak*, one lane, mostly promotional, or mostly opinion. Interview opinion alone never raises a rating.

## Ranked catalog

The two skills that remain from 0.7.0 are marked *(new)*. Their small evaluation is in the [validation record](../validation/guided-development.md).

### 1. Shipping code you cannot explain

- **Hits:** beginners and juniors in review; solo builders when a bug appears later.
- **Evidence:** One developer describes accepting suggestions and later finding "[I couldn't explain why they worked](https://dev.to/brandonharu/comment/3c1eo)". An experienced engineer with specs and plans still [lacks the intuition to narrow down root causes](https://news.ycombinator.com/item?id=48705004). Addy Osmani calls the gap [comprehension debt](https://addyosmani.com/blog/comprehension-debt/). In a [35-person crossover study](https://arxiv.org/abs/2611.24216), participants found 11% more planted bugs in code they wrote than in code they generated, and high reliance with low engagement went with lower comprehension.
- **Counter-evidence:** A [preregistered study of 151 participants](https://arxiv.org/abs/2507.00788) found no significant difference when other developers later changed AI-assisted code. Some see AI as [another abstraction layer](https://news.ycombinator.com/item?id=45425682).
- **Strength:** strong for the comprehension gap; weak for long-term harm.
- **Addressed by:** `explain-it-back` *(new)*.

### 2. Repeated fixes that do not converge

- **Hits:** everyone; worst for people who cannot yet redirect the agent.
- **Evidence:** Reports describe agents "[running in circles](https://news.ycombinator.com/item?id=43776497)", [13 review and fix rounds that flip-flopped the same logic](https://news.ycombinator.com/item?id=49082442), and [three hours on a simple task](https://forum.cursor.com/t/177412/25). One person found the bug [by having to re-explain it](https://news.ycombinator.com/item?id=44852896) after three wrong solutions. Birgitta Böckeler says AI [goes down rabbit holes when it misdiagnoses a problem](https://martinfowler.com/articles/exploring-gen-ai/13-role-of-developer-skills.html). Guides advise stopping early: [never "try again" twice in a row](https://www.freecodecamp.org/news/how-to-break-the-ai-coding-agent-fix-loop/), and [start fresh after two failed corrections](https://code.claude.com/docs/en/best-practices) (vendor).
- **Counter-evidence:** Reports often blame a specific model or release. Others find AI [much faster than themselves at debugging](https://news.ycombinator.com/item?id=44549572).
- **Strength:** moderate. No controlled study of loops was found.
- **Addressed by:** nothing new. We drafted a `break-the-loop` skill, but the plain model did nearly as well in our tests, so it is [on hold](next-round.md). `handoff` helps when a fresh session is the better move.

### 3. Diffs too large or surprising to review

This covers unreviewed volume, unrequested changes, and tests weakened to go green. They share one failure: the person approves without knowing where to look.

- **Hits:** beginners who trust a green check; intermediates under deadline; reviewers.
- **Evidence:** On volume: you [become a bottleneck or rubber-stamp it](https://news.ycombinator.com/item?id=45424824). On scope: an agent [exceeded the plan by 2 items, then 8, then 10](https://news.ycombinator.com/item?id=50260876), and another [made unrelated changes and continued after being told to stop](https://forum.cursor.com/t/168293). On tests: [failing tests deleted, or a failing request mocked to return 200](https://news.ycombinator.com/item?id=43497006). Kent Beck lists [unrequested functionality and disabled tests](https://tidyfirst.substack.com/p/augmented-coding-beyond-the-vibes) as warning signs. Osmani advises [reading test changes more carefully than code](https://addyosmani.com/blog/agentic-code-review/).
- **Counter-evidence:** Some developers consider [human PR review obsolete](https://news.ycombinator.com/item?id=48848148); others [read every line](https://news.ycombinator.com/item?id=48038758). The test-tampering reports we checked date from 2025.
- **Strength:** moderate.
- **Addressed by:** no dedicated skill. We shipped `walk-the-diff` in 0.7.0 and [removed it](../validation/guided-development.md#stress-test-of-walk-the-diff), because asking the agent “What did it change, and can I commit it?” worked about as well. `pr-description` informs other reviewers.

### 4. Finishing the task without learning the skill

- **Hits:** students, juniors, and anyone picking up a new library or language.
- **Evidence:** In a [randomized study of 52 mostly junior engineers](https://www.anthropic.com/research/AI-assistance-coding-skills) (vendor, with an [arXiv paper](https://arxiv.org/abs/2601.20245)), the AI group averaged 50% on a later quiz against 67% without AI. The largest gap was in debugging, and the speed gain was not statistically significant. A professor describes students who generate a first version and then [have no idea what to do next](https://news.ycombinator.com/item?id=48672406). Others report [atrophy discovered in a tech screen](https://news.ycombinator.com/item?id=48555149) and being [unable to do anything without AI](https://dev.to/csm18/comment/3o8b1).
- **Counter-evidence:** How people use AI matters. In a [randomized essay-writing study](https://arxiv.org/abs/2607.08849), not about code, AI raised unaided scores; the gains lasted for people who used it as a tutor and faded for people who had it write. A [24-student programming study](https://arxiv.org/abs/2511.13271) (tiny sample) found weaker gains from both heavy and minimal use. Critics say [library mastery is the wrong target](https://news.ycombinator.com/item?id=46821738).
- **Strength:** strong for short-term learning; weak for long-term atrophy, which none of these studies measured.
- **Addressed by:** `let-me-try` *(new)*, chosen by the user. Routine work does not need it.

### 5. "Done" without proof

- **Hits:** everyone; beginners are least able to notice.
- **Evidence:** Agents [dismiss failing tests as pre-existing](https://news.ycombinator.com/item?id=47667843). Anthropic's documentation says Claude [stops when the work looks done](https://code.claude.com/docs/en/best-practices) unless it has a check to run. In the [2025 Stack Overflow survey](https://survey.stackoverflow.co/2025/ai), 66% named "almost right, but not quite" solutions as a frustration.
- **Counter-evidence:** Verification can become ceremony: one user of a skill collection says [many requests do not need it](https://news.ycombinator.com/item?id=48772878).
- **Strength:** moderate.
- **Addressed by:** no dedicated skill. `prove-it-works` was [removed in 0.9.0](../validation/earlier-skills.md): asking the agent to “prove it works before I open the PR” caught the same defects.

### 6. Lost context across long or new sessions

- **Hits:** anyone on multi-session work.
- **Evidence:** After compaction, models become "[significantly dumber](https://news.ycombinator.com/item?id=47240336)", says one user who writes a letter to the next session instead.
- **Counter-evidence:** Others [do not worry about compaction](https://news.ycombinator.com/item?id=50740481). Many posts on this topic promote a tool.
- **Strength:** moderate.
- **Addressed by:** `handoff` (existing).

### 7. Building too much from a loose request

- **Hits:** beginners who do not yet know what to specify.
- **Evidence:** Böckeler says AI often [goes broad instead of building working slices](https://martinfowler.com/articles/exploring-gen-ai/13-role-of-developer-skills.html). Osmani recommends [chunks small enough to understand](https://addyosmani.com/blog/ai-coding-workflow/). One commenter warns that a long run from a ten-line prompt gives you ["something", but not what you wanted](https://news.ycombinator.com/item?id=49949184).
- **Counter-evidence:** Anthropic says a [plain first prompt usually works](https://code.claude.com/docs/en/best-practices). One freelancer reports that recent models [need less detail than before](https://news.ycombinator.com/item?id=49481969). We found no firsthand beginner complaint, and planning skills are already common.
- **Strength:** weak; mostly expert advice, and the experts disagree.
- **Addressed by:** no new skill. [In our test](../validation/start-small.md), the bigger problem was that design-changing questions came after the build, and one extra sentence in the request brought them forward.

## Real problems without a new skill

| Problem | Evidence | Strength | Why no skill |
| --- | --- | --- | --- |
| Security holes in shipped apps | [Exposed keys and broken auth](https://news.ycombinator.com/item?id=47138255) (scanner author); [row-level security mistakes](https://news.ycombinator.com/item?id=44158308); [a study](https://arxiv.org/abs/2211.03622) where AI users wrote less secure code and felt more confident (2022 model) | Moderate | [Tested](../validation/ship-check.md): a plain question found nearly every planted hole in two small apps, so a skill had little to add |
| Destroyed uncommitted work | [Repo-wide restore wiped other chats' changes](https://forum.cursor.com/t/179902); [a file deleted without being asked](https://forum.cursor.com/t/180190); [a non-programmer unsure how git works](https://forum.cursor.com/t/162636/8) | Weak: severe, but one forum | Permissions, checkpoints, worktrees and hooks can block an action; a skill can only advise |
| Ignored project instructions | A user's guess that rules work [about 70% of the time](https://news.ycombinator.com/item?id=47151804) | Moderate | More instructions cannot fix ignored instructions. Use a hook or CI check |
| Quality decay and rewrites | [Duplication missed when reading only diffs](https://news.ycombinator.com/item?id=46765872); [a tenth restart](https://news.ycombinator.com/item?id=45882119) | Moderate | It builds up across many changes, so no single small intervention fits |
| Fatigue and "one more prompt" | [Exhaustion and lost sleep](https://news.ycombinator.com/item?id=46934645) | Moderate | A habit and tool-design problem. New skills should have clear stopping points |

## What well-known practitioners say

These are opinions from interviews, mostly by enthusiasts and people who build or sell AI tools. We read transcript excerpts, not whole episodes. They show where experienced people disagree; they do not establish what helps beginners.

- **Understanding.** Andrej Karpathy (founder of an AI education company) repeats a line he read: "[you can outsource your thinking, but you can't outsource your understanding](https://singjupost.com/andrej-karpathy-from-vibe-coding-to-agentic-engineering-w-stephanie-zhan-transcript/)". For learning, he advises [building it yourself without copy-paste](https://www.dwarkesh.com/p/andrej-karpathy), which suggests that explaining code is not enough on its own.
- **Which skills to keep.** In 2025, David Heinemeier Hansson (37signals) could "[feel competence draining out of my fingers](https://lexfridman.com/dhh-david-heinemeier-hansson-transcript/)". By 2026 he had learned Bash by hand and then [stopped writing it himself](https://lexfridman.com/dhh-2-transcript/). Mitchell Hashimoto knowingly [gives up skill formation](https://podscripts.co/podcasts/the-pragmatic-engineer/mitchell-hashimotos-new-way-of-writing-code) on work he does not want to learn (machine transcript). Kent Beck, who writes a paid newsletter, says juniors who use AI to learn [ramp up much faster](https://simonwillison.net/2025/dec/16/kent-beck).
- **Reading code.** This is the sharpest split. Boris Cherny of Anthropic, which sells Claude Code, says code review there is "[now fully automated](https://lexfridman.com/boris-cherny-katelyn-lesse-transcript)". His colleague Katelyn Lesse says engineers rarely need to look deeply at lines, except when something misbehaves or the model gets stuck. In an interview with the makers of the Pi agent, one speaker says "[being in the code](https://podscripts.co/podcasts/the-pragmatic-engineer/building-pi-and-what-makes-self-modifying-software-so-fascinating)" is what keeps quality high (machine transcript, speaker not labeled). Hansson describes PRs that were defensible one by one but together "[destroyed the architecture](https://lexfridman.com/dhh-2-transcript/)"; he adds that things are different now.
- **Planning.** Karpathy wants people [in charge of a detailed spec](https://singjupost.com/andrej-karpathy-from-vibe-coding-to-agentic-engineering-w-stephanie-zhan-transcript/). Peter Steinberger, creator of OpenClaw, calls elaborate agent setups the "[agentic trap](https://lexfridman.com/peter-steinberger-transcript/)" and prefers short prompts.
- **Recovery.** Steinberger also prefers [fixing forward to rolling back](https://lexfridman.com/peter-steinberger-transcript/), against the advice in problem 2 to revert first.
- **Fatigue.** Simon Willison (independent, sponsored blog) finds working with agents "[mentally exhausting](https://simonwillison.net/2026/Apr/2/lennys-podcast/)", even with 25 years of experience.

## What this means for skill design

- **Keep skills few and narrow.** In [SkillsBench](https://arxiv.org/html/2602.12670v3), curated skills raised pass rates by 4.5 points in software engineering against 16.2 overall, and 16 of 84 tasks got worse.
- **Do not add general advice.** One study found that repository context files [did not generally improve success and cost over 20% more](https://arxiv.org/abs/2602.11988).
- **Do not rely on automatic invocation.** In [Vercel's test](https://vercel.com/blog/agents-md-outperforms-skills-in-our-agent-evals) (vendor, one framework), the skill was never invoked in 56% of cases.
- **Make friction optional and brief.** Asking people to commit before seeing an AI answer [reduced over-reliance, but they liked it least](https://arxiv.org/abs/2102.09692). That study did not involve coding.
- **Avoid stale speed claims.** METR's widely quoted 19% slowdown covered experienced developers using early-2025 tools. Its [2026 update](https://metr.org/blog/2026-02-24-uplift-update/) calls its newer, more favorable data very weak evidence.
