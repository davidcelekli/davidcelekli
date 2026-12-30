<picture>
  <source media="(max-width: 600px)" srcset="./assets/hero-mobile.svg">
  <img src="./assets/hero.svg" width="100%" alt="David M. Celekli. I build the systems underneath revenue. Open-source tools for revenue operations: 18 agent skills and an end-to-end audit, 288 wiki pages with 588 source notes, 147 questions in an open metrics benchmark, MIT licence and runs on your own exports.">
</picture>

<p align="center"><a href="https://davidcelekli.com"><picture><source media="(max-width: 600px)" srcset="./assets/box-website-mobile.svg"><img src="./assets/box-website.svg" width="20%" alt="Website: davidcelekli.com"></picture></a><a href="https://www.linkedin.com/in/davidmcelekli"><picture><source media="(max-width: 600px)" srcset="./assets/box-linkedin-mobile.svg"><img src="./assets/box-linkedin.svg" width="20%" alt="LinkedIn"></picture></a><a href="https://davidcelekli.com/wiki/"><picture><source media="(max-width: 600px)" srcset="./assets/box-wiki-mobile.svg"><img src="./assets/box-wiki.svg" width="20%" alt="Read the RevOps wiki"></picture></a><a href="https://github.com/search?q=author%3Adavidcelekli+type%3Apr+is%3Amerged+-user%3Adavidcelekli+-user%3Arudycelekli+-repo%3Aespocrm%2Fcla&type=pullrequests"><picture><source media="(max-width: 600px)" srcset="./assets/box-merged-mobile.svg?v=123"><img src="./assets/box-merged.svg?v=123" width="20%" alt="Pull requests merged into other people's projects"></picture></a><a href="https://github.com/search?q=author%3Adavidcelekli+type%3Apr+is%3Aopen+-user%3Adavidcelekli+-user%3Arudycelekli&type=pullrequests"><picture><source media="(max-width: 600px)" srcset="./assets/box-open-mobile.svg?v=205"><img src="./assets/box-open.svg?v=205" width="20%" alt="Pull requests open in other people's projects"></picture></a></p>

I've spent 14+ years in revenue operations, building the systems underneath revenue: territory models, forecasting, pipeline, quote-to-cash, usage-based billing and GTM data. In the open I do three things. I publish the RevOps tools I'd want on day one of a new job. I fix the wrong numbers I find in other people's finance, CRM and analytics software. And I write about questions outside work, starting with "Zero." My career and results are on [davidcelekli.com](https://davidcelekli.com). A deeper look at my upstream contributions, repos and eval work, and how each was built and tested, is on [davidcelekli.github.io](https://davidcelekli.github.io/).

## At a glance

<!-- glance:start -->
<table>
<tr><th align="left">Record</th><th align="right">Value</th></tr>
<tr><td>Merged pull requests</td><td align="right">123 across 49 projects</td></tr>
<tr><td>Decided pull requests merged</td><td align="right">75% (3 of 4; 95% CI 30.1–95.4%)</td></tr>
<tr><td>Median time to merge</td><td align="right">10.0 hours</td></tr>
<tr><td>Open pull requests</td><td align="right">205 across 123 projects</td></tr>
<tr><td>Star reach, projects with a merged pull request</td><td align="right">481.1k stars across 49 projects</td></tr>
<tr><td>Star reach, all projects contributed to</td><td align="right">1.44M stars across 147 projects</td></tr>
</table>

<sub>From GitHub's public API, updated daily, last on December 22, 2026; merge rate and time from the record on davidcelekli.github.io. Projects I own or collaborate on are left out.</sub>
<!-- glance:end -->

| What | Where |
|:--|:--|
| **RevOps tools** | [18 agent skills and an end-to-end audit](https://github.com/davidcelekli/davidc-revops), a [288-page wiki](https://davidcelekli.com/wiki/) with 588 source notes, and a [147-question metrics benchmark](https://github.com/davidcelekli/revops-metrics-bench-data) |
| **Upstream fixes** | [The full list below](#upstream-contributions), sorted by project stars |
| **Method** | [davidcelekli.github.io](https://davidcelekli.github.io/): how targets are picked and fixes proven, the 14 ways AI judges produced wrong scores, how the wiki, skills and evals were built, and the eval roadmap. Eval statistics use [Gradia](https://www.gradiahq.com) |
| **Writing** | ["ZERO"](https://play.google.com/store/books/details?id=KH3KEQAAQBAJ), a free 59-page ebook, and the [zero thesis](https://github.com/davidcelekli/zero-thesis) behind it |

## What I build in the open

| Project | What it gives you |
|:--|:--|
| **[davidc&#8209;revops](https://github.com/davidcelekli/davidc-revops)** | 18 agent skills and an end-to-end audit. They read the exports you already have and show the evidence behind each answer. MIT. |
| **[RevOps wiki](https://davidcelekli.com/wiki/)** | 288 pages on metrics, failure modes, roles and stages, from first touch to renewal, with 588 source notes behind them. Each of the 83 metrics has a machine-readable definition the skills are tested against. |
| **[RevOps Metrics](https://github.com/davidcelekli/revops-metrics-bench-data)** | 147 simulated questions that test whether a model can calculate NRR, pipeline coverage, win rate and four other metrics from a stated rule. |

<picture>
  <source media="(max-width: 600px)" srcset="./assets/system-dark-mobile.svg">
  <img src="./assets/system-dark.svg" width="100%" alt="The 18 RevOps skills grouped by revenue stage, with the complete audit running across every stage and the wiki underneath. The same list, with links, is below.">
</picture>

<details>
<summary><strong>All 18 skills, with links</strong></summary>

| Revenue stage | Skills |
|:--|:--|
| Marketing and demand | [ICP scoring](https://github.com/davidcelekli/davidc-revops/tree/main/skills/revops-icp-scoring) · [Lead lifecycle](https://github.com/davidcelekli/davidc-revops/tree/main/skills/revops-lead-lifecycle) · [Marketing performance](https://github.com/davidcelekli/davidc-revops/tree/main/skills/revops-marketing-performance) |
| Sales and deal execution | [Pipeline and forecast](https://github.com/davidcelekli/davidc-revops/tree/main/skills/revops-pipeline-health-forecast) · [Stage conversion](https://github.com/davidcelekli/davidc-revops/tree/main/skills/revops-stage-conversion) · [Win/loss](https://github.com/davidcelekli/davidc-revops/tree/main/skills/revops-win-loss) · [Call notes to CRM](https://github.com/davidcelekli/davidc-revops/tree/main/skills/revops-call-notes-to-crm) |
| Contract to cash | [CPQ](https://github.com/davidcelekli/davidc-revops/tree/main/skills/revops-cpq) · [Deal desk](https://github.com/davidcelekli/davidc-revops/tree/main/skills/revops-deal-desk) · [Contract extract](https://github.com/davidcelekli/davidc-revops/tree/main/skills/revops-contract-extract) · [Billing and collections](https://github.com/davidcelekli/davidc-revops/tree/main/skills/revops-billing-collections) |
| Delivery and customer success | [Onboarding and support](https://github.com/davidcelekli/davidc-revops/tree/main/skills/revops-onboarding-support) |
| Renewal and expansion | [Renewals](https://github.com/davidcelekli/davidc-revops/tree/main/skills/revops-renewals) |
| RevOps operating system | [CRM data audit](https://github.com/davidcelekli/davidc-revops/tree/main/skills/revops-crm-data-audit) · [Territories](https://github.com/davidcelekli/davidc-revops/tree/main/skills/revops-territories) · [Quota and capacity](https://github.com/davidcelekli/davidc-revops/tree/main/skills/revops-quota-capacity) · [Dashboards](https://github.com/davidcelekli/davidc-revops/tree/main/skills/revops-dashboards) · [Board deck check](https://github.com/davidcelekli/davidc-revops/tree/main/skills/revops-board-deck-check) |

</details>

Install them in Claude Code:

```
/plugin marketplace add davidcelekli/davidc-revops
/plugin install revops-cpq@davidc-revops
```

### Do the skills help?

On 98 new simulated businesses, 90-day plans written with the skills passed 575 of 588 rubric checks, against 258 to 274 without them, and a blind judge preferred the plan with the skills in 98 of 98 pairs.

<details>
<summary><strong>How it was tested, and every round so far</strong></summary>

Claude Sonnet 5.5 wrote two 90-day plans for each simulated business scenario, one with the skills and wiki and one without. Both could search the web. A separate run of the same model graded each pair without knowing which plan was which, then graded them again with the order swapped.

| | With the skills | Without |
|:--|--:|--:|
| Rubric checks passed | 575 of 588 | 258 to 274 of 588 |
| Plans passing all six checks | 86 of 98 | 0 of 98 |
| Judge preferred | 98 of 98 | 0 to 1 of 98 |
| Median time per plan | 33 s | 20 s |

These are the fourth round: 98 new scenarios, fixed before the plan-writing rules were tightened, each pair graded blind twice and averaged. The previous rules scored 561.5 checks with 75 plans passing all six; plan by plan, the new rules gained 25 checks and lost 7. Before the run the gain had to beat a 16-check noise bar, and at 13.5 it missed; the write-up argues most of that bar is the judge's pairwise contrast rather than noise. The judge agreed with its own second grading on 91% of checks and picked the same plan in 98 of 98 pairs. Earlier rounds: the first run passed 493 of 600 checks with 37 plans passing all six, and without the skills the model was then better at stating what it didn't know (93 against 81), because the skills led plans to quote outside figures as facts; after fixes, rounds 2 and 3 on 100 scenarios built from the same interview notes passed 566 and 579 of 600. An earlier held-out run on 50 new scenarios, with GPT-6.2 Sol, passed 291 of 300 checks with the skills and 229 without. Ratings by human practitioners are still pending. [Every round, rubric, dataset and verdict](https://github.com/davidcelekli/davidc-revops/blob/main/bench/skills-ab/README.md). Dataset checks and judge statistics use [Gradia](https://www.gradiahq.com), by Rudy Celekli, which I collaborate on.

</details>

## Writing

| Work | What it is |
|:--|:--|
| **["ZERO": How Nothingness Generates Reality, Consciousness and Everything Else](https://play.google.com/store/books/details?id=KH3KEQAAQBAJ)** | A free 59-page ebook on Google Play, published in March 2026 under the name David Mizrahi Celekli. It asks what follows if the total energy of the universe is zero. |
| **[zero-thesis](https://github.com/davidcelekli/zero-thesis)** | The research behind the book: four papers across physics, mathematics, philosophy and consciousness science, a 12,000-word synthesis and a formal paper. February 2026, CC BY-SA 4.0. |

## Upstream contributions

<!-- contributions:start -->
**123 pull requests merged across 49 projects, and 205 open across 123 projects.** Most fix a wrong result at its cause; the rest add tests, features or reference material a project was missing. <sub>Counts and stars update daily from GitHub, last on December 22, 2026.</sub>

[Every merged fix, by project, with what it changed](CONTRIBUTIONS.md) · [The same fixes by theme](https://davidcelekli.github.io/#upstream) · [Every open pull request](CONTRIBUTIONS.md#open-for-review)
<!-- contributions:end -->

[**See every merged pull request**](https://github.com/search?q=author%3Adavidcelekli+type%3Apr+is%3Amerged+-user%3Adavidcelekli+-user%3Arudycelekli+-repo%3Aespocrm%2Fcla&type=pullrequests) · [**See what's open**](https://github.com/search?q=author%3Adavidcelekli+type%3Apr+is%3Aopen+-user%3Adavidcelekli+-user%3Arudycelekli&type=pullrequests)

## Get in touch

Found a wrong number in one of these tools, or want a skill for something they don't cover? [Open an issue](https://github.com/davidcelekli/davidc-revops/issues) or a pull request. For anything else, write to me through [davidcelekli.com](https://davidcelekli.com) or on [LinkedIn](https://www.linkedin.com/in/davidmcelekli). The method behind all of this is at [davidcelekli.github.io](https://davidcelekli.github.io/).
