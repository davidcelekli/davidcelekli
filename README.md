<picture>
  <source media="(max-width: 600px)" srcset="./assets/hero-mobile.svg">
  <img src="./assets/hero.svg" width="100%" alt="David M. Celekli. AI-native revenue operations. Run by AI agents, checked with evals.">
</picture>

<p align="center"><a href="https://cal.com/david-m-celekli-tzxl2e/30min"><picture><source media="(max-width: 600px)" srcset="./assets/box-call-mobile.svg"><img src="./assets/box-call.svg" width="16.6%" alt="Book a 30-minute call"></picture></a><a href="https://davidcelekli.com?utm_source=github&utm_medium=profile-readme&utm_campaign=box"><picture><source media="(max-width: 600px)" srcset="./assets/box-website-mobile.svg"><img src="./assets/box-website.svg" width="16.6%" alt="Website: davidcelekli.com"></picture></a><a href="https://www.linkedin.com/in/davidmcelekli"><picture><source media="(max-width: 600px)" srcset="./assets/box-linkedin-mobile.svg"><img src="./assets/box-linkedin.svg" width="16.6%" alt="LinkedIn"></picture></a><a href="https://davidcelekli.com/wiki/?utm_source=github&utm_medium=profile-readme&utm_campaign=box"><picture><source media="(max-width: 600px)" srcset="./assets/box-wiki-mobile.svg"><img src="./assets/box-wiki.svg" width="16.6%" alt="Read the RevOps wiki"></picture></a><a href="https://github.com/search?q=author%3Adavidcelekli+type%3Apr+is%3Amerged+-user%3Adavidcelekli+-user%3Arudycelekli+-repo%3Aespocrm%2Fcla&type=pullrequests"><picture><source media="(max-width: 600px)" srcset="./assets/box-merged-mobile.svg?v=661"><img src="./assets/box-merged.svg?v=661" width="16.6%" alt="Pull requests merged into other people's projects"></picture></a><a href="https://github.com/search?q=author%3Adavidcelekli+type%3Apr+is%3Aopen+-user%3Adavidcelekli+-user%3Arudycelekli&type=pullrequests"><picture><source media="(max-width: 600px)" srcset="./assets/box-open-mobile.svg?v=300"><img src="./assets/box-open.svg?v=300" width="16.6%" alt="Pull requests open in other people's projects"></picture></a></p>

**14+ years building the systems underneath revenue:** territories, forecasting, pipeline, quote-to-cash, usage-based billing and GTM data. Now I work on one question: when an AI agent does revenue work, how do you know its numbers and advice are right?

## How I work

<picture><source media="(prefers-color-scheme: dark) and (max-width: 600px)" srcset="./assets/flow-dark-mobile.svg"><source media="(max-width: 600px)" srcset="./assets/flow-light-mobile.svg"><source media="(prefers-color-scheme: dark)" srcset="./assets/flow-dark.svg"><img src="./assets/flow-light.svg" width="100%" alt="How the work is built. Knowledge: a sourced wiki defines each metric and how it goes wrong. Procedure: skills give the steps an agent follows. Arithmetic: deterministic scripts compute every number. Proof: evals grade the result blind and twice, and misses are published."></picture>

Agents choose what to run; scripts do the counting. A bug is reproduced with a worked number before any fix, and the fix lands with a test that fails on the old code. Noise is measured before any claim. When several models agree against an answer key, the key is checked first. A round that misses its bar is published as a miss.

## In operating roles

| Result | Where |
|:--|:--|
| **4.1M** companies scored and enriched by FireGTM, the GTM intelligence tool I designed and launched | Firecrawl, 2026 |
| **30% → 95%** SOC 2 readiness in Vanta, reached within two months | Firecrawl, 2026 |
| **$200K+** saved each year by consolidating the tech stack and bringing vendor tools in-house | People Data Labs, 2024–26 |
| **$30M** ARR added as the company grew from 60 to 250 people, on the systems, reporting, territories and operating cadences I built | Ease, 2022–24 |
| **10 → 5** days to close the books for the combined $100M+ ARR business | Ease, 2022–24 |
| **7 figures** of first-year revenue from a new revenue stream I modeled, launched and ran | Ease, 2019–22 |
| **95%** forecast accuracy after I overhauled sales operations across three global territories | ScienceLogic, 2018 |
| **$10M** added revenue a year from sales and pipeline efficiency, after I co-founded global revenue and sales operations | comScore, 2014–18 |

Every role, with a résumé you can question: [davidcelekli.com](https://davidcelekli.com?utm_source=github&utm_medium=profile-readme&utm_campaign=results).

## Do the skills work?

<picture><source media="(prefers-color-scheme: dark) and (max-width: 600px)" srcset="./assets/gains-dark-mobile.svg"><source media="(max-width: 600px)" srcset="./assets/gains-light-mobile.svg"><source media="(prefers-color-scheme: dark)" srcset="./assets/gains-dark.svg"><img src="./assets/gains-light.svg" width="100%" alt="Gain over no skills on 50 held-out scenarios, checks passed of 300: these skills +10.5, public pack A +5.0, pack B +3.5, pack C minus 2.0. Only these skills clear the noise between two blind gradings."></picture>

On 50 decision cases the skills were never tuned on, only these skills beat no skills by more than the noise; [three public RevOps skill packs](https://github.com/davidcelekli/davidc-revops/blob/main/bench/skills-ab/heldout-opus/README.md#against-three-public-revops-skill-packs) did not. The gain is +10.5 of 300 checks (95% CI 5.5 to 16.5), with 13 of 50 scenarios better and 1 worse. [The held-out test](https://github.com/davidcelekli/davidc-revops/blob/main/bench/skills-ab/heldout-opus/README.md)

- **Grounding in a sourced wiki:** 35 → 58 of 64 held-out cases right. [Workpaper](https://davidcelekli.github.io/#method)
- **Arithmetic on messy data:** 199,755 of 199,758 checks right, across 100 simulated companies. [Bench](https://github.com/davidcelekli/davidc-revops/tree/main/bench)
- **A consistent AI judge:** it agrees with itself on 90.9% of checks (κ 0.78). [Workpaper E](https://davidcelekli.github.io/#evals)
- **Long tasks graded by code:** no measurable difference yet. [Benchmark](https://davidcelekli.com/benchmark?utm_source=github&utm_medium=profile-readme&utm_campaign=benchmark)
- **Limits:** one model family writes and judges, no RevOps practitioner has rated the reports yet, and four of the six checks are passed with and without skills in every scenario.

Plans and noise rules are committed before any output exists, held-out sets are checked for contamination, and agent tasks count only once a reference solution scores 1 and a broken run scores 0. Judges grade blind and twice, in swapped order, with [Gradia](https://www.gradiahq.com), the evaluation framework by Rudy Celekli. Every figure, traced to its source: [davidcelekli.github.io](https://davidcelekli.github.io/?utm_source=github&utm_medium=profile-readme&utm_campaign=intro).

## Open-source tools

<a href="https://github.com/davidcelekli/davidc-revops"><picture><source media="(prefers-color-scheme: dark) and (max-width: 600px)" srcset="./assets/card-skills-dark-mobile.svg"><source media="(max-width: 600px)" srcset="./assets/card-skills-light-mobile.svg"><source media="(prefers-color-scheme: dark)" srcset="./assets/card-skills-dark.svg"><img src="./assets/card-skills-light.svg" width="49%" alt="Agent skills: 23 agent skills and a complete audit. Read your exports, show the evidence. MIT."></picture></a> <a href="https://davidcelekli.com/wiki/?utm_source=github&utm_medium=profile-readme&utm_campaign=card"><picture><source media="(prefers-color-scheme: dark) and (max-width: 600px)" srcset="./assets/card-wiki-dark-mobile.svg"><source media="(max-width: 600px)" srcset="./assets/card-wiki-light-mobile.svg"><source media="(prefers-color-scheme: dark)" srcset="./assets/card-wiki-dark.svg"><img src="./assets/card-wiki-light.svg" width="49%" alt="RevOps wiki: 359 wiki pages, 761 source notes. Definitions an agent can be held to."></picture></a>
<a href="https://davidcelekli.com/mcp-server?utm_source=github&utm_medium=profile-readme&utm_campaign=card"><picture><source media="(prefers-color-scheme: dark) and (max-width: 600px)" srcset="./assets/card-tools-dark-mobile.svg"><source media="(max-width: 600px)" srcset="./assets/card-tools-light-mobile.svg"><source media="(prefers-color-scheme: dark)" srcset="./assets/card-tools-dark.svg"><img src="./assets/card-tools-light.svg" width="49%" alt="Live tools: 3 MCP servers with 42 read-only tools. Calculators, demos, an Ask box."></picture></a> <a href="https://davidcelekli.github.io/#evals"><picture><source media="(prefers-color-scheme: dark) and (max-width: 600px)" srcset="./assets/card-evals-dark-mobile.svg"><source media="(max-width: 600px)" srcset="./assets/card-evals-light-mobile.svg"><source media="(prefers-color-scheme: dark)" srcset="./assets/card-evals-dark.svg"><img src="./assets/card-evals-light.svg" width="49%" alt="Evals: 147 questions in a metrics benchmark. Plans committed before any result."></picture></a>

▶ **[Try the price sheet transformer demo in your browser](https://davidcelekli.github.io/price-sheet-transformer/)**: a transformer that prices an order exactly and shows which prices, discounts and terms it read.

Each of the 115 metrics in the wiki has a definition the skills are tested against. [RevOps Metrics](https://github.com/davidcelekli/revops-metrics-bench-data) is a 147-question metrics benchmark for calculating NRR, pipeline coverage, win rate and more from a stated rule. Also: the [price sheet transformer](https://github.com/davidcelekli/price-sheet-transformer), a Rust model with no dependencies whose weights are calculated from a rate card instead of trained, prices an order exactly. [Try it in your browser](https://davidcelekli.github.io/price-sheet-transformer/): change the order form and see which prices, discounts and terms the model read. The three live MCP servers are free and read-only: [connect one](https://davidcelekli.com/mcp-server?utm_source=github&utm_medium=profile-readme&utm_campaign=list).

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

## Upstream

Most bugs in evaluation, billing and reporting code don't crash. They return a plausible number. I find them in other people's software and fix them at the cause, and some changes add the tests, features or reference material a project was missing; each fix is reviewed by that project's maintainers, and states its AI assistance unless the project's rules forbid that line.

<!-- glance:start -->
<table>
<tr><th align="left">Record</th><th align="right">Value</th></tr>
<tr><td>Merged pull requests</td><td align="right">661 across 176 projects</td></tr>
<tr><td>Decided pull requests merged</td><td align="right">95% (649 of 681; 95% CI 93.4–96.7%)</td></tr>
<tr><td>Median time to merge</td><td align="right">9.4 hours</td></tr>
<tr><td>Open pull requests</td><td align="right">300 across 204 projects</td></tr>
<tr><td>Star reach, projects with a merged pull request</td><td align="right">1.63M stars across 176 projects</td></tr>
<tr><td>Star reach, all projects contributed to</td><td align="right">3.32M stars across 326 projects</td></tr>
</table>

<sub>From GitHub's public API, updated daily, last on January 2, 2027; merge rate and time from the record on davidcelekli.github.io. Projects I own or collaborate on are left out.</sub>
<!-- glance:end -->

| Project | What was wrong | Merged |
|:--|:--|:--|
| **Google DeepMind** gbench | A grader read the "a" in "Deferred revenue is a liability" as answer A, and passed "$2.5 billion" for "$2.5 million". | [#130](https://github.com/google-deepmind/gbench/pull/130) [#131](https://github.com/google-deepmind/gbench/pull/131) |
| **NVIDIA** SkillEvaluator | Scoring with and without a skill on different checks gave the no-skill arm 1.4 on a 0-to-1 scale. | [#1157](https://github.com/NVIDIA/SkillEvaluator/pull/1157) |
| **Microsoft** SkillOpt | A financial-table answer of (1,234) scored as +1,234, and "$5.2 billion" matched "$5.2 million". | [#589](https://github.com/microsoft/SkillOpt/pull/589) |
| **Hugging Face** Repo2RLEnv | A correct fix scored 0 for its location; a patch to the wrong file scored 0.875. | [#379](https://github.com/huggingface/Repo2RLEnv/pull/379) |
| **Comet** Opik | Resuming an interrupted run turned a 75% pass rate into 100%. | [#10698](https://github.com/comet-ml/opik/pull/10698) |
| ruflo | $125 spent against a $100 agent budget read as $100, so new agents still started. | [#5488](https://github.com/ruvnet/ruflo/pull/5488) |

Every project, sorted by stars, is in [CONTRIBUTIONS.md](CONTRIBUTIONS.md).

<details>
<summary><b>16 more fixes</b>, from AWS Labs, NVIDIA NeMo, Google, Tencent, LangChain, Genspark and projects with over 40,000 stars</summary>

| Project | What was wrong | Merged |
|:--|:--|:--|
| **AWS Labs** Stickler | A credit note written $(1,250.00) scored as +1,250, so dropping the minus got full marks. | [#871](https://github.com/awslabs/stickler/pull/871) |
| **NVIDIA NeMo** labs-molt | An eval where 2 of 8 rollouts came back scored 1.0 and stayed the best checkpoint for good. | [#373](https://github.com/NVIDIA-NeMo/labs-molt/pull/373) |
| **Google** AgentMesh | Built-in rates stopped at older models, so a Claude Opus 4.6 request read $3.94 instead of $1.31. | [#1162](https://github.com/google/agentmesh/pull/1162) |
| **Tencent** TeamAI CLI | An ended promotion price charged 100 sample GPT-5.6 Sol requests $12.00 instead of $16.00. | [#2715](https://github.com/Tencent/teamai-cli/pull/2715) |
| **LangChain** Azure | Evaluators that need the agent's tool definitions never received them, so they gave no score. | [#1538](https://github.com/langchain-ai/langchain-azure/pull/1538) |
| **Genspark** GenOffice | A customer typed as Acme, ACME and acme made three rows that added up to 330 instead of 180. | [#3551](https://github.com/genspark-ai/genoffice/pull/3551) |
| claude-mem | The agent cost report showed $0.00 for a second computer although the total included its cost. | [#8621](https://github.com/thedotmack/claude-mem/pull/8621) |
| OmniRoute | Cached and reasoning tokens counted twice, so a plan showed 4.12 billion tokens used instead of 2.12 billion. | [#24759](https://github.com/cheaper-inference/OmniRoute/pull/24759) |
| reverse-api-engineer | Runs on the default Gemini 4 model had no price, so a run that cost $1.31 showed $0. | [#380](https://github.com/kalil0321/reverse-api-engineer/pull/380) |
| career-ops | An interview that ended in rejection counted as no progress, so 4 of 12 applications through one channel showed as 0 of 12. | [#10538](https://github.com/career-ops-hq/career-ops/pull/10538) |
| last30days | A revision returning one good result scored P@5 1.00, above a baseline with 4 good of 5. | [#2035](https://github.com/mvanhorn/last30days-skill/pull/2035) |
| AnythingLLM | A Postgres query's sales total of 1,500.00 was dropped and only the refunds reached the model. | [#7915](https://github.com/Mintplex-Labs/anything-llm/pull/7915) |
| CowAgent | With 100 of 1,540 judge calls failing, a 76.3% memory-benchmark score showed as about 71%. | [#4838](https://github.com/zhayujie/CowAgent/pull/4838) |
| PraisonAI | A judge that wrote its verdict in bold had passes counted as fails, so 4 passes of 4 showed a 25% pass rate. | [#9116](https://github.com/MervinPraison/PraisonAI/pull/9116) |
| WrenAI | A filter with an "or" in it let rows past the other filters, so at-risk revenue in one region showed 600 instead of 400. | [#2968](https://github.com/Canner/WrenAI/pull/2968) |
| Invio, DeskcommCRM | A dashboard added euros and yen into one total; a deal moved between pipelines counted twice in the win rate. | [#212](https://github.com/kittendevv/Invio/pull/212) [#6916](https://github.com/melgarafael/DeskcommCRM/pull/6916) |

</details>

<!-- contributions:start -->
[Every merged fix, by project, with what it changed](CONTRIBUTIONS.md) · [The same fixes by theme](https://davidcelekli.github.io/#upstream) · [Every open pull request](CONTRIBUTIONS.md#open-for-review)
<!-- contributions:end -->

## Private work

Some work stays private so it can't leak into training or tuning, or because its numbers aren't settled. I'm happy to walk through any of it on a call.

<details>
<summary><b>Six projects</b>, described not linked</summary>

- **Revenue task environments.** Containerised agent tasks inside simulated companies, graded by code. Rule-following tasks proved too easy for frontier models; the current tasks hide shifting economics and score the value an agent creates.
- **Held-out evaluation set.** The scenarios and keys behind the held-out result above. The plan, scripts, key hashes and every verdict are public.
- **Contract ambiguity finder.** Reads a contract, order form or single clause, finds the pricing and payment terms two people could honestly read two ways, and calculates what each question is worth in dollars. Testing it on real contracts comes next.
- **Learning pipeline.** A daily job reads what went wrong in logged runs and opens each proposed rule change as a pull request, held behind tests and my review.
- **Site insights.** A dashboard on Cloudflare's free tier that separates people, AI assistants fetching a page for someone, training crawlers and MCP tool calls, and follows a visit through to a booked call.
- **Agent delivery team.** Specialist agents under a delivery lead, plus an auditor that replays frozen engagements and proposes edits backed by the replay.

</details>

## Outside work: ZERO

<a href="https://play.google.com/store/books/details?id=KH3KEQAAQBAJ"><img align="right" width="110" src="https://play.google.com/books/publisher/content/images/frontcover/KH3KEQAAQBAJ?fife=w300" alt="Cover of the book ZERO: How Nothingness Generates Reality, Consciousness and Everything Else"></a>

**What if reality as a whole is one undivided consciousness, and each of us is that consciousness seen from one place?** A short book, *"ZERO": How Nothingness Generates Reality, Consciousness and Everything Else*, free on Google Play [in English](https://play.google.com/store/books/details?id=KH3KEQAAQBAJ) and [in Turkish](https://play.google.com/store/books/details?id=jcrJEQAAQBAJ), and an open research project, [The Complete State](https://github.com/davidcelekli/zero-thesis), that tests the idea formally.

<details>
<summary>What the research proves, assumes and leaves open</summary>

| | Where it stands |
|:--|:--|
| **Assumed** | That the whole is consciousness. This is an axiom, and nothing in the project proves it. |
| **Proved, in a simple model** | A whole that sets nothing apart includes every perspective, and seeing from one place never breaks its balance. |
| **Derived, for one yes-or-no question** | Quantum theory's rule for chances, from four conditions. Two of them resemble completeness and balance, but are stronger. The mathematics was already known, and is credited. |
| **Failed and rebuilt** | The first account of a shared world conflicted with quantum theory. One version of the simplicity hypothesis failed its test. |
| **Open** | Why experience feels like anything, and how to get from here to space, time and the rest of physics. |

The book (59 pages, March 2026) starts from a puzzle: if the energy of the universe adds up to zero, why is there anything at all? It moves from the quantum vacuum to Buddhist śūnyatā, and from Spencer-Brown's *Laws of Form* to neuroscience. The research states its axioms, proves what it can, and tests the rest in code.

Start with [the two-page summary](https://github.com/davidcelekli/zero-thesis/blob/main/zero-thesis.md), [the full argument](https://github.com/davidcelekli/zero-thesis/blob/main/nothingness-as-generative-ground.md) or [the thirteen experiments](https://github.com/davidcelekli/zero-thesis/blob/main/foundations/experiments.md). If you're a physicist or a philosopher and can see where it breaks, please [open an issue](https://github.com/davidcelekli/zero-thesis/issues). The [revised edition](https://github.com/davidcelekli/zero-thesis/blob/main/book/ZERO-revised-edition.pdf) of the book is a free PDF.

</details>
<br clear="right">

## Get in touch

Found a wrong number in one of these tools? [Open an issue](https://github.com/davidcelekli/davidc-revops/issues) or a pull request. For anything else, [book a 30-minute call](https://cal.com/david-m-celekli-tzxl2e/30min), use [the contact form](https://davidcelekli.com/contact?utm_source=github&utm_medium=profile-readme&utm_campaign=contact) or find me on [LinkedIn](https://www.linkedin.com/in/davidmcelekli).
