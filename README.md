<picture>
  <source media="(max-width: 600px)" srcset="./assets/hero-mobile.svg">
  <img src="./assets/hero.svg" width="100%" alt="David M. Celekli. I build the systems underneath revenue. Open-source tools for revenue operations: 23 agent skills and an end-to-end audit, 359 wiki pages with 761 source notes, 147 questions in an open metrics benchmark, MIT licence and runs on your own exports.">
</picture>

<p align="center"><a href="https://cal.com/david-m-celekli-tzxl2e/30min"><picture><source media="(max-width: 600px)" srcset="./assets/box-call-mobile.svg"><img src="./assets/box-call.svg" width="16.6%" alt="Book a 30-minute call"></picture></a><a href="https://davidcelekli.com?utm_source=github&utm_medium=profile-readme&utm_campaign=box"><picture><source media="(max-width: 600px)" srcset="./assets/box-website-mobile.svg"><img src="./assets/box-website.svg" width="16.6%" alt="Website: davidcelekli.com"></picture></a><a href="https://www.linkedin.com/in/davidmcelekli"><picture><source media="(max-width: 600px)" srcset="./assets/box-linkedin-mobile.svg"><img src="./assets/box-linkedin.svg" width="16.6%" alt="LinkedIn"></picture></a><a href="https://davidcelekli.com/wiki/?utm_source=github&utm_medium=profile-readme&utm_campaign=box"><picture><source media="(max-width: 600px)" srcset="./assets/box-wiki-mobile.svg"><img src="./assets/box-wiki.svg" width="16.6%" alt="Read the RevOps wiki"></picture></a><a href="https://github.com/search?q=author%3Adavidcelekli+type%3Apr+is%3Amerged+-user%3Adavidcelekli+-user%3Arudycelekli+-repo%3Aespocrm%2Fcla&type=pullrequests"><picture><source media="(max-width: 600px)" srcset="./assets/box-merged-mobile.svg?v=532"><img src="./assets/box-merged.svg?v=532" width="16.6%" alt="Pull requests merged into other people's projects"></picture></a><a href="https://github.com/search?q=author%3Adavidcelekli+type%3Apr+is%3Aopen+-user%3Adavidcelekli+-user%3Arudycelekli&type=pullrequests"><picture><source media="(max-width: 600px)" srcset="./assets/box-open-mobile.svg?v=300"><img src="./assets/box-open.svg?v=300" width="16.6%" alt="Pull requests open in other people's projects"></picture></a></p>

<p align="center"><a href="https://gitranks.com/profile/davidcelekli"><img src="https://gitranks.com/badge/user/davidcelekli/rank.svg?by=contributions" alt="davidcelekli on GitRanks: contrib rank #4,806 · top 0.5%"></a></p>

**AI-native revenue operations. 14+ years building the systems underneath revenue, now run by AI agents and checked with evals.** The systems: territories, forecasting, pipeline, quote-to-cash, usage-based billing and GTM data. The question underneath: when an agent does revenue operations work, how do you know its numbers and its advice are right? I build the knowledge, agent skills and evaluations that hold agents to that standard. The same checks find wrong numbers in other people's AI-evaluation, finance and CRM software, and I fix them upstream.

**How I think: knowledge, then procedure, then arithmetic.** A sourced wiki says what each revenue metric means and how it goes wrong. Agent skills turn that into procedures, deterministic scripts compute every number, and evaluations test the result. The same rules find bugs in other people's software.

Career and results: [davidcelekli.com](https://davidcelekli.com?utm_source=github&utm_medium=profile-readme&utm_campaign=intro). The method, with every figure traced to its source: [davidcelekli.github.io](https://davidcelekli.github.io/?utm_source=github&utm_medium=profile-readme&utm_campaign=intro). To talk about a role, consulting or a project: **[book a 30-minute call](https://cal.com/david-m-celekli-tzxl2e/30min)**.

## Selected results

| Question | Result | Evidence |
|:--|:--|:--|
| Do the skills improve an agent's decisions on cases they were never tuned on? | **+10.5 of 300 rubric checks**, 95% CI 5.5 to 16.5; 13 of 50 scenarios better, 1 worse (sign test p = 0.002). All of the gain is in naming one owner (+7) and putting first what blocks the decision (+3.5). | [Held-out rerun, Claude Opus 5.6](https://github.com/davidcelekli/davidc-revops/blob/main/bench/skills-ab/heldout-opus/README.md), plan committed before any output |
| Do public RevOps skill packs do the same? | +5, +3.5 and −2 checks, with 95% CIs of −0.5 to 11, −1.5 to 8.5 and −8 to 4: none distinguishable from no skills. | [Same 50 cases, packs anonymised](https://github.com/davidcelekli/davidc-revops/blob/main/bench/skills-ab/heldout-opus/README.md#against-three-public-revops-skill-packs) |
| Does grounding skills in a sourced wiki make them more accurate? | 35 → 58 of 64 held-out wiki-keyed cases (55% → 91%; Wilson 95% intervals 43–66% and 81–96%) after one blind round of fixes. | [Workpaper 0](https://davidcelekli.github.io/#method) |
| Is the AI judge consistent enough to trust? | Agrees with itself on 90.9% of checks when regrading in swapped order (κ 0.78, where 1 is perfect agreement and 0 is chance); 5 of 600 verdicts changed on the held-out rerun. Two checks never reached κ 0.60 and are reported as the weakest figures. | [Workpaper E](https://davidcelekli.github.io/#evals), statistics with [Gradia](https://www.gradiahq.com) |
| Do the skills help on long tasks graded by code? | **No measurable difference**: 0.702 without skills, 0.707 with them, 0.694 for the strongest public pack. | [Benchmark](https://davidcelekli.com/benchmark?utm_source=github&utm_medium=profile-readme&utm_campaign=benchmark) |
| Do the skills' scripts get the arithmetic right on messy data? | 199,755 of 199,758 checks on 100 simulated companies; 0 of 41,191 planted decoys flagged. | [100-company bench](https://github.com/davidcelekli/davidc-revops/tree/main/bench) |
| Does work outside my own control hold up? | Other projects' maintainers review every upstream change before it merges; the merge rate, with its 95% interval, updates daily below. | [Outside review](#outside-review) |

<sub>How to read it: a 95% CI is the range the true gain most likely falls in; the sign test counts scenarios the skills won against lost and asks how likely that split is by chance. Intervals for the first two rows come from 20,000 bootstrap resamples of the 50 scenarios in the published verdict files; the write-up's own pre-registered noise rule reaches the same verdicts. The negative result stays in on purpose.</sub>

## How I work with agents

- **Agents choose, scripts count.** An agent decides what to run; deterministic scripts compute every number it reports.
- **Reproduce before any code.** Each upstream bug is shown on the project's own main branch with a worked number before a fix is written, and the fix lands with a test, most of them shown failing on the old code.
- **Measured like any other system.** Agent output goes through pre-registered plans, held-out sets and blind, order-swapped judges, and the misses stay in the write-up.
- **People decide what merges.** Every upstream change is reviewed by that project's maintainers, and each description states AI assistance in the form the project asks for.

## In operating roles

| Result | Where |
|:--|:--|
| **$30M** ARR added as the company grew from 60 to 250 people, on the systems, reporting, territories and operating cadences I built | Ease, 2022–24 |
| **10 → 5** days to close the books for the combined $100M+ ARR business | Ease, 2022–24 |
| **95%** forecast accuracy after I overhauled sales operations across three global territories | ScienceLogic, 2018 |
| **4.1M** companies scored and enriched by FireGTM, the GTM intelligence tool I designed and launched | Firecrawl, 2026 |
| **$200K+** saved each year by consolidating the tech stack and bringing vendor tools in-house | People Data Labs, 2024–26 |

Every role, with the résumé you can question: [davidcelekli.com](https://davidcelekli.com?utm_source=github&utm_medium=profile-readme&utm_campaign=results).

## Outside review

Every upstream change is reviewed by another project's maintainers before it merges: the one test of this work I don't control.

<!-- glance:start -->
<table>
<tr><th align="left">Record</th><th align="right">Value</th></tr>
<tr><td>Merged pull requests</td><td align="right">532 across 134 projects</td></tr>
<tr><td>Decided pull requests merged</td><td align="right">96% (532 of 554; 95% CI 94.1–97.4%)</td></tr>
<tr><td>Median time to merge</td><td align="right">8.6 hours</td></tr>
<tr><td>Open pull requests</td><td align="right">300 across 206 projects</td></tr>
</table>

<sub>From GitHub's public API, updated daily, last on December 29, 2026; merge rate and time from the record on davidcelekli.github.io. Projects I own or collaborate on are left out.</sub>
<!-- glance:end -->

## Use it

<a href="https://github.com/davidcelekli/davidc-revops"><picture><source media="(prefers-color-scheme: dark) and (max-width: 600px)" srcset="./assets/card-skills-dark-mobile.svg"><source media="(max-width: 600px)" srcset="./assets/card-skills-light-mobile.svg"><source media="(prefers-color-scheme: dark)" srcset="./assets/card-skills-dark.svg"><img src="./assets/card-skills-light.svg" width="49%" alt="Agent skills: 23 agent skills and a complete audit. Read your exports, show the evidence. MIT."></picture></a> <a href="https://davidcelekli.com/wiki/?utm_source=github&utm_medium=profile-readme&utm_campaign=card"><picture><source media="(prefers-color-scheme: dark) and (max-width: 600px)" srcset="./assets/card-wiki-dark-mobile.svg"><source media="(max-width: 600px)" srcset="./assets/card-wiki-light-mobile.svg"><source media="(prefers-color-scheme: dark)" srcset="./assets/card-wiki-dark.svg"><img src="./assets/card-wiki-light.svg" width="49%" alt="RevOps wiki: 359 wiki pages, 761 source notes. Definitions an agent can be held to."></picture></a>
<a href="https://davidcelekli.com/mcp-server?utm_source=github&utm_medium=profile-readme&utm_campaign=card"><picture><source media="(prefers-color-scheme: dark) and (max-width: 600px)" srcset="./assets/card-tools-dark-mobile.svg"><source media="(max-width: 600px)" srcset="./assets/card-tools-light-mobile.svg"><source media="(prefers-color-scheme: dark)" srcset="./assets/card-tools-dark.svg"><img src="./assets/card-tools-light.svg" width="49%" alt="Live tools: 3 MCP servers with 42 read-only tools. Calculators, demos, an Ask box."></picture></a> <a href="https://davidcelekli.github.io/#evals"><picture><source media="(prefers-color-scheme: dark) and (max-width: 600px)" srcset="./assets/card-evals-dark-mobile.svg"><source media="(max-width: 600px)" srcset="./assets/card-evals-light-mobile.svg"><source media="(prefers-color-scheme: dark)" srcset="./assets/card-evals-dark.svg"><img src="./assets/card-evals-light.svg" width="49%" alt="Evals: 147 questions in a metrics benchmark. Plans committed before any result."></picture></a>

- **[davidc&#8209;revops](https://github.com/davidcelekli/davidc-revops)**: 23 agent skills and an end-to-end audit, MIT. They read the exports you already have and show the evidence behind each answer.
- **[RevOps wiki](https://davidcelekli.com/wiki/?utm_source=github&utm_medium=profile-readme&utm_campaign=list)**: a 359-page wiki with 761 source notes. Each of the 115 metrics has a machine-readable definition the skills are tested against.
- **[RevOps Metrics](https://github.com/davidcelekli/revops-metrics-bench-data)**: a 147-question metrics benchmark. Can a model calculate NRR, pipeline coverage, win rate and four other metrics from a stated rule?
- **Live MCP servers**: profile, docs and revops at davidcelekli.com/mcp, free and read-only with no key; the revops server is submitted to OpenAI's ChatGPT app directory. [Connect a server](https://davidcelekli.com/mcp-server?utm_source=github&utm_medium=profile-readme&utm_campaign=list) · [API and docs](https://davidcelekli.com/developers?utm_source=github&utm_medium=profile-readme&utm_campaign=list)

<details>
<summary><strong>All 23 skills, with links</strong></summary>

<picture>
  <source media="(prefers-color-scheme: dark) and (max-width: 600px)" srcset="./assets/system-dark-mobile.svg">
  <source media="(max-width: 600px)" srcset="./assets/system-light-mobile.svg">
  <source media="(prefers-color-scheme: dark)" srcset="./assets/system-dark.svg">
  <img src="./assets/system-light.svg" width="100%" alt="The 23 RevOps skills grouped by revenue stage, with the complete audit running across every stage and the wiki underneath. The same list, with links, is below.">
</picture>

| Revenue stage | Skills |
|:--|:--|
| Marketing and demand | [ICP scoring](https://github.com/davidcelekli/davidc-revops/tree/main/skills/revops-icp-scoring) · [Lead lifecycle](https://github.com/davidcelekli/davidc-revops/tree/main/skills/revops-lead-lifecycle) · [Marketing performance](https://github.com/davidcelekli/davidc-revops/tree/main/skills/revops-marketing-performance) · [Outbound compliance](https://github.com/davidcelekli/davidc-revops/tree/main/skills/revops-outbound-compliance) |
| Sales and deal execution | [Pipeline and forecast](https://github.com/davidcelekli/davidc-revops/tree/main/skills/revops-pipeline-health-forecast) · [Stage conversion](https://github.com/davidcelekli/davidc-revops/tree/main/skills/revops-stage-conversion) · [Deal inspection](https://github.com/davidcelekli/davidc-revops/tree/main/skills/revops-deal-inspection) · [Win/loss](https://github.com/davidcelekli/davidc-revops/tree/main/skills/revops-win-loss) · [Partner deals](https://github.com/davidcelekli/davidc-revops/tree/main/skills/revops-partner-deals) · [Call notes to CRM](https://github.com/davidcelekli/davidc-revops/tree/main/skills/revops-call-notes-to-crm) |
| Contract to cash | [CPQ](https://github.com/davidcelekli/davidc-revops/tree/main/skills/revops-cpq) · [Deal desk](https://github.com/davidcelekli/davidc-revops/tree/main/skills/revops-deal-desk) · [Contract extract](https://github.com/davidcelekli/davidc-revops/tree/main/skills/revops-contract-extract) · [Billing and collections](https://github.com/davidcelekli/davidc-revops/tree/main/skills/revops-billing-collections) |
| Delivery and customer success | [Onboarding and support](https://github.com/davidcelekli/davidc-revops/tree/main/skills/revops-onboarding-support) · [Feedback themes](https://github.com/davidcelekli/davidc-revops/tree/main/skills/revops-feedback-themes) |
| Renewal and expansion | [Renewals](https://github.com/davidcelekli/davidc-revops/tree/main/skills/revops-renewals) · [Account plays](https://github.com/davidcelekli/davidc-revops/tree/main/skills/revops-account-plays) |
| RevOps operating system | [CRM data audit](https://github.com/davidcelekli/davidc-revops/tree/main/skills/revops-crm-data-audit) · [Territories](https://github.com/davidcelekli/davidc-revops/tree/main/skills/revops-territories) · [Quota and capacity](https://github.com/davidcelekli/davidc-revops/tree/main/skills/revops-quota-capacity) · [Dashboards](https://github.com/davidcelekli/davidc-revops/tree/main/skills/revops-dashboards) · [Board deck check](https://github.com/davidcelekli/davidc-revops/tree/main/skills/revops-board-deck-check) |

</details>

```
/plugin marketplace add davidcelekli/davidc-revops
/plugin install revops-cpq@davidc-revops
claude mcp add --transport http davidcelekli-revops https://davidcelekli.com/mcp/revops
```

## Contributions to AI evaluation

Most failures in evaluation code don't crash. They return a plausible score. These are merged fixes in evaluation and agent tooling from AI labs and widely used eval frameworks; the [failure catalogue](https://davidcelekli.github.io/#judges) groups them by how the score went wrong.

| Project | What was wrong, and what happens now | Merged |
|:--|:--|:--|
| **Google DeepMind** gbench | A grader read the "a" in "Deferred revenue is a liability" as answer A, and passed "$2.5 billion" for "$2.5 million". It now reads the chosen letter and whole numbers; run summaries show a 95% interval. | [#130](https://github.com/google-deepmind/gbench/pull/130) [#131](https://github.com/google-deepmind/gbench/pull/131) [#186](https://github.com/google-deepmind/gbench/pull/186) |
| **NVIDIA** SkillEvaluator | Scoring an agent with and without a skill on different checks gave the no-skill arm 1.4 on a 0-to-1 scale. | [#1157](https://github.com/NVIDIA/SkillEvaluator/pull/1157) |
| **NVIDIA** AutoFA | Unreadable runs counted as 0 steps, so 40-step failures averaged 20 and looked shorter than passes. They're now left out, with the count shown. | [#105](https://github.com/NVIDIA/AutoFA/pull/105) |
| **NVlabs** nanolize | A check whose tests were all skipped, for example with no GPU, reported a pass on broken code. It's now inconclusive. | [#88](https://github.com/NVlabs/nanolize/pull/88) |
| **Hugging Face** Repo2RLEnv | The reward for AI coding fixes gave a correct fix 0 for its location, and a patch to the wrong file 0.875. Now 0.5 and 0.715. | [#379](https://github.com/huggingface/Repo2RLEnv/pull/379) [#381](https://github.com/huggingface/Repo2RLEnv/pull/381) |
| **AWS Labs** Stickler | A credit note written $(1,250.00) scored as +1,250, so an extraction model that dropped the minus got full marks. | [#871](https://github.com/awslabs/stickler/pull/871) |
| **Google Cloud** BigQuery Agent Analytics SDK | Agent failures can now be ranked by the business results they cost, not only by how often they happen. | [#1138](https://github.com/GoogleCloudPlatform/BigQuery-Agent-Analytics-SDK/pull/1138) |
| **Comet** Opik | AI-judge scores off the 0-to-10 scale were recorded as 96–100%, and resuming an interrupted run turned a 75% pass rate into 100%. | [#10558](https://github.com/comet-ml/opik/pull/10558) [#10698](https://github.com/comet-ml/opik/pull/10698) |
| **AgentScope** OpenJudge | A judge timeout scored the agent 0 in 17 graders, so a network outage looked like a bad agent. | [#296](https://github.com/agentscope-ai/OpenJudge/pull/296) |
| tool-eval-bench | Repeating 20 questions ten times narrowed a 50% score's interval to 43–57% instead of 30–70%. | [#420](https://github.com/SeraphimSerapis/tool-eval-bench/pull/420) |
| judge-checker | The self-preference check misread hosted model names, reporting a bias of 0.075 where it was 0.15, under the 0.1 limit. | [#85](https://github.com/Ade-Adeleke/judge-checker/pull/85) |

## RevOps correctness, upstream

Each rule a skill enforces, and each failure mode the wiki defines, is a test I run on other people's software. Where a tool breaks one, I reproduce the case on its main branch and fix it with a test.

| Rule | Where it's defined | A merged fix that applies it |
|:--|:--|:--|
| Amounts in different currencies are never added without a rate | [billing-collections](https://github.com/davidcelekli/davidc-revops/tree/main/skills/revops-billing-collections), [renewals](https://github.com/davidcelekli/davidc-revops/tree/main/skills/revops-renewals) and [feedback-themes](https://github.com/davidcelekli/davidc-revops/tree/main/skills/revops-feedback-themes) skills | [Invio #212](https://github.com/kittendevv/Invio/pull/212): the dashboard added euros and yen into one total |
| A win rate says what it counts, and each deal counts once | wiki: [undefined win rate](https://github.com/davidcelekli/davidc-revops/blob/main/skills/revops-complete-audit/references/wiki/failure-modes/undefined-win-rate.md), [opportunity win rate](https://github.com/davidcelekli/davidc-revops/blob/main/skills/revops-complete-audit/references/wiki/metrics/opportunity-win-rate.md) | [DeskcommCRM #6916](https://github.com/melgarafael/DeskcommCRM/pull/6916): a deal moved to another pipeline counted twice, showing 25% instead of 33.3% |
| A deal past its close date is flagged, not forecast as on track | [crm-data-audit](https://github.com/davidcelekli/davidc-revops/tree/main/skills/revops-crm-data-audit) skill; wiki: [stale pipeline](https://github.com/davidcelekli/davidc-revops/blob/main/skills/revops-complete-audit/references/wiki/failure-modes/stale-pipeline.md) | [DeskcommCRM #6471](https://github.com/melgarafael/DeskcommCRM/pull/6471): the forecast now shows how much comes from deals whose close date has passed |
| Overdue invoices are a figure of their own | [billing-collections](https://github.com/davidcelekli/davidc-revops/tree/main/skills/revops-billing-collections) skill; wiki: [overdue invoices not chased](https://github.com/davidcelekli/davidc-revops/blob/main/skills/revops-complete-audit/references/wiki/failure-modes/overdue-invoices-not-chased.md), [days sales outstanding](https://github.com/davidcelekli/davidc-revops/blob/main/skills/revops-complete-audit/references/wiki/metrics/days-sales-outstanding.md) | [inkvoice #82](https://github.com/pigontech/inkvoice/pull/82): the cash-flow forecast dropped invoices already past due |
| A rate carries its sample size and an interval | Wilson intervals in 10 skills | [tool-eval-bench #420](https://github.com/SeraphimSerapis/tool-eval-bench/pull/420): repeating 20 questions ten times made a 50% score look far more certain than it was |
| An AI grader's output is checked before it's trusted | the evals and the [AI-judge failure catalogue](https://davidcelekli.github.io/#judges) | [Opik #10558](https://github.com/comet-ml/opik/pull/10558): a scorer accepted 15 on its 0-to-10 scale |

One bug came from the skills themselves. Running NVIDIA's SkillEvaluator on this skill pack gave 16 false warnings, fixed in [SkillEvaluator #1158](https://github.com/NVIDIA/SkillEvaluator/pull/1158).

<!-- contributions:start -->
**532 pull requests merged across 134 projects, and 300 open across 206 projects.** Most fix a wrong result at its cause; the rest add tests, features or reference material a project was missing. <sub>Counts and stars update daily from GitHub, last on December 29, 2026.</sub>

[Every merged fix, by project, with what it changed](CONTRIBUTIONS.md) · [The same fixes by theme](https://davidcelekli.github.io/#upstream) · [Every open pull request](CONTRIBUTIONS.md#open-for-review)
<!-- contributions:end -->

## Method

```mermaid
flowchart LR
  W["RevOps wiki<br/>sourced definitions"] --> S["Agent skills<br/>procedures"]
  S --> C["Scripts<br/>every count and rate"]
  C --> E["Evals<br/>plans fixed before results"]
  E -. "misses become new rules" .-> S
  S -- "the same rules, on other software" --> U["Upstream fixes"]
  W --> L["Live MCP servers"]
  S --> L
```

- **Evaluations are experiments.** Plans and noise rules are committed before any output exists, inputs are frozen by hash, held-out sets are checked for contamination, and judges grade blind, twice, in swapped order.
- **Several baselines.** No skills, earlier versions of the rules, and three public skill packs.
- **The tests are tested.** Mutation testing, metamorphic tests, fuzzing with messy exports, byte-identical reruns and adversarial inputs.
- **Misses stay in the write-up.** A round that missed its pre-set bar is reported as a miss.

Judge statistics use [Gradia](https://www.gradiahq.com), the evaluation framework by Rudy Celekli. [The full method](https://davidcelekli.github.io/#method).

## Private work, described not linked

Some work stays private: test sets that must not leak into training or tuning, visitor data, and work whose numbers aren't settled. I'm happy to walk through any of it on a call.

- **Held-out evaluation set.** The scenarios, keys and reports behind the held-out result above are held back so no model or skill author can tune against them, and for practitioner review. The plan, scripts, key hashes and every verdict are public.
- **Learning pipeline.** A daily job reads what went wrong in logged runs, distils it into proposed rule changes and opens each as a pull request held behind tests and review. Running since 28 December 2026.
- **Revenue task environments.** Agent tasks set inside simulated companies, each with a reference solution that must score 1 and a broken run that must score 0 before any agent is graded. Tasks that only test rule-following proved too easy for current frontier models; the work now is tasks that need judgement. Design: [workpaper F](https://davidcelekli.github.io/#roadmap).
- **Site insights.** Analytics on Cloudflare's free tier that separates people, AI assistants fetching a page for someone, training crawlers and MCP tool calls.

## Limits and open questions

- **One model family writes and judges.** No RevOps practitioner has rated the reports yet.
- **Ceiling.** On the held-out set, four of the six checks are passed by both arms in every scenario, so the rubric can no longer separate them there.
- **Home advantage.** My skills were tuned on the same six checks, using other scenarios, so the comparison with public packs isn't neutral.
- **Long tasks.** On code-graded hands-on jobs the skills make no measurable difference yet.
- **Synthetic scenarios.** Short and inspired by public cases; several touch a case the wiki also covers.
- **The metrics benchmark** has no model run and no human check of its items yet.

## Get in touch

Found a wrong number in one of these tools? [Open an issue](https://github.com/davidcelekli/davidc-revops/issues) or a pull request. For anything else, [book a 30-minute call](https://cal.com/david-m-celekli-tzxl2e/30min), write through [the contact form](https://davidcelekli.com/contact?utm_source=github&utm_medium=profile-readme&utm_campaign=contact) or find me on [LinkedIn](https://www.linkedin.com/in/davidmcelekli).

<sub>Outside work: ["ZERO": How Nothingness Generates Reality, Consciousness and Everything Else](https://play.google.com/store/books/details?id=KH3KEQAAQBAJ), a free ebook, and [the research behind it](https://github.com/davidcelekli/zero-thesis).</sub>
