<!-- github-navigation -->
<p align="center">
  <a href="https://rz-logic.github.io/ai-usage-techniques/"><strong>🌐 Open the interactive guide ↗</strong></a> &nbsp;·&nbsp; <a href="https://rz-logic.github.io/ai-usage-techniques/#practices">My techniques</a> &nbsp;·&nbsp; <a href="https://rz-logic.github.io/ai-usage-techniques/#catalogue">37 techniques</a> &nbsp;·&nbsp; <a href="https://rz-logic.github.io/ai-usage-techniques/#index">375 entries</a>
</p>
<!-- /github-navigation -->

<p align="center">
  <img src="assets/using-ai-well.webp" alt="Using AI Well — Research, writing, analysis, and code" width="100%"/>
</p>

<h1 align="center">AI Usage Techniques Research</h1>

<p align="center">
  <strong>I tested how AI teams divide work, catch mistakes and check sources.</strong><br/>
  Published research and my own experiments · Rizwan&nbsp;Ahmed,&nbsp;ACCA · 12&nbsp;December&nbsp;2026
</p>

<p align="center">
  <a href="PRACTICES.md"><img src="assets/badges/techniques.svg" alt="19 techniques and lessons from my experiments"/></a>
  <a href="CATALOGUE.md"><img src="assets/badges/catalogue.svg" alt="37 research topics"/></a>
  <a href="#-my-workflows"><img src="assets/badges/workflows.svg" alt="8 workflows including 2 adaptations"/></a>
  <a href="EVIDENCE.md"><img src="assets/badges/evidence.svg" alt="375 evidence entries"/></a>
  <br/>
  <a href="RESULTS.md#models-used-in-my-experiments"><img src="assets/badges/claude.svg" alt="Claude Opus 5.5, Sonnet 5.5 and Haiku 5.5"/></a>
  <a href="RESULTS.md#models-used-in-my-experiments"><img src="assets/badges/codex.svg" alt="GPT Sol 6.2 in Codex"/></a>
  <a href="RESULTS.md#models-used-in-my-experiments"><img src="assets/badges/muse.svg" alt="Muse Wonder"/></a>
  <a href="RESULTS.md#models-used-in-my-experiments"><img src="assets/badges/qwen.svg" alt="Qwen 4.0 Max"/></a>
  <br/>
  <a href="LICENSE"><img src="assets/badges/research-license.svg" alt="Original research and data licensed under CC BY 4.0"/></a>
  <a href="LICENSE"><img src="assets/badges/code-license.svg" alt="Code licensed under MIT"/></a>
  <a href="DATA.md#run-the-checks"><img src="assets/badges/checks.svg" alt="Run the checks with Python 3.10 or newer"/></a>
  <a href="https://github.com/RZ-Logic/ai-usage-techniques/actions/workflows/ci.yml"><img src="https://github.com/RZ-Logic/ai-usage-techniques/actions/workflows/ci.yml/badge.svg?branch=main" alt="CI status for the research checks and guide on main" height="28"/></a>
</p>

<p align="center">
  <a href="PRACTICES.md"><strong>My&nbsp;techniques</strong></a> •
  <a href="METHODS.md">Methods</a> •
  <a href="INITIAL.md">Findings</a> •
  <a href="RESULTS.md">Experiments</a> •
  <a href="CATALOGUE.md">37&nbsp;techniques</a> •
  <a href="#-can-a-cheaper-model-keep-up-with-a-stronger-one">Haiku&nbsp;workflow</a> •
  <a href="EVIDENCE.md">Evidence</a> •
  <a href="DATA.md">Data&nbsp;&amp;&nbsp;checks</a>
</p>

---

## 🔬 Techniques from my experiments

<details open>
<summary><strong>An independent review found problems my first team missed.</strong></summary>

Across six repository reviews, one Codex read added an estimated **28.67 medium-or-higher findings per job** beyond a Claude review round. The median was **21**. Some counts came from sampling, and the scoring procedure changed after the pilot. [See all six reviews](RESULTS.md#results-by-job) · [How I estimated the gain](RESULTS.md#paired-reviews)

**How to apply it.** Give two reviewers the same snapshot and scope. Keep their notes separate until both finish, then verify the issues only one reviewer found.

</details>

<details>
<summary><strong>A quote can match the source and still answer the wrong question.</strong></summary>

Across eight annual reports, every quotation matched. Haiku used one assessment date for four questions about when problems were first identified. [How the spot check changed the scores](RESULTS.md#spot-check)

**How to apply it.** Name the event first. If the report gives the date of an assessment, look for separate evidence of when the problem was first identified.

</details>

[**Explore all 19 techniques and lessons**](PRACTICES.md) · [What I would stop doing](PRACTICES.md#what-i-would-stop-doing)

## 🧰 My workflows

The first six workflows come from my own projects and experiments. I adapted the last two from research on numerical checks and writing.

<details>
<summary><strong>Research a question</strong></summary>

Scope the question, collect evidence in parallel, grade each claim, challenge the draft and synthesize.

**How I judge the result.** Check the final text against each source. Record gaps and dates separately.

[Full method](METHODS.md#source-backed-research)

</details>

<details>
<summary><strong>Pull facts from a document</strong></summary>

Record the answer, supporting passage and location. Mark missing facts explicitly.

**How I judge the result.** Match every date to its event. Check a sample of answers the reviewer accepted.

[Full method](METHODS.md#document-extraction)

</details>

<details>
<summary><strong>Review an entire repository</strong></summary>

Assign specialists to different failure modes. Verify their claims, merge duplicates and compare with an isolated outside read.

**How I judge the result.** Count additional verified problems at each severity.

[Full method](METHODS.md#whole-repository-review)

</details>

<details>
<summary><strong>Check a proposed defect</strong></summary>

Reproduce it, compare the baseline, check intent, narrow the scope, then rate severity.

**How I judge the result.** I developed these checks after one test of 85 claims on 13 pull requests. The full procedure remains untested.

[Full method](METHODS.md#five-check-verifier)

</details>

<details>
<summary><strong>Revise a patch</strong></summary>

Keep the original. Give the reviewer the issue, old code and patch. Revise once, then check both versions.

**How I judge the result.** Count problems removed, retained and introduced separately.

[Full method](METHODS.md#one-revision)

</details>

<details>
<summary><strong>Check a large Codex review</strong></summary>

Group 4–6 claims by area. Give second reviewers a different question and batch related claims together.

**How I judge the result.** Audit a sample of findings checked once. Track missed high-severity findings and rating changes. **Pilot.**

[Full method](METHODS.md#batched-verification)

</details>

<details>
<summary><strong>Check a calculation</strong></summary>

Trace the inputs to their source. Set the units, period and tolerance, then recalculate independently.

**How I judge the result.** Test a matching example and a deliberate mismatch. The check should flag only the mismatch.

[Full method](METHODS.md#numerical-analysis)

</details>

<details>
<summary><strong>Edit source-based writing</strong></summary>

Compare each revised claim with its source. Keep the dates, population and conditions attached to the claim.

**How I judge the result.** If one sentence became two, check that the source supports both. Watch for wording that turns an association into a cause.

[Full method](METHODS.md#writing-and-synthesis)

</details>

### The seven practices I started with

The original plan marked these seven as already in use. The [full catalogue](CATALOGUE.md) also covers alternatives I investigated.

| ID | Practice | Current reading of the evidence |
| --- | --- | --- |
| [C8](evidence/C8.md) | Persistent memory and instructions | Correct stale project instructions. Removing three memory rules gave too little evidence to judge memory as a whole. |
| [V2](evidence/V2.md) | Fresh-context review | Give the reviewer a concrete task and a way to demonstrate a failure. A short review without execution missed every defect in one replay. |
| [V3](evidence/V3.md) | Cross-vendor review | Keep an independent read for consequential work. Verify its extra claims. |
| [V4](evidence/V4.md) | Red team arguing the opposite | Record which objections change the answer. After a strong code review, a red-team critic led a plain check on [four patches to one](RESULTS.md#red-team-after-a-strong-review), short of significance. I keep it and check every point. |
| [O1](evidence/O1.md) | Parallel search and review | Assign specialist agents to individual areas alongside general reviewers. Give a bounded fix to one implementer. |
| [M1](evidence/M1.md) | Different models for different roles | The comparisons changed several things at once. The best mix remains open. |
| [M2](evidence/M2.md) | High effort by default, maximum for key roles | I kept high effort for fixes. Checks flagged [24 of 53 patches at high effort and 33 at medium](RESULTS.md#effort-and-test-first-instructions). Medium used 18% fewer weighted tokens. |

## 📊 Initial findings · November

### What helped

| Technique | Result and decision |
| --- | --- |
| [Outside review, one revision, regression check](INITIAL.md#outside-review) | On 17 patches, the revision removed **14 of 20** defects identified by Codex. Two fixes weakened on later inputs. The revision introduced **6 new wrong results** across 5 of 15 changed patches. The same Codex reviewer found five. Hidden tests caught one. |
| [Correct stale commands and paths](INITIAL.md#standing-instructions) | Sonnet used a stale path **40/40 → 0/40** times with equal fix success. The authors called the drop from 7.8 to 5.8 tool calls exploratory. A separate Codex conflict instruction raised test passes from **78.8% to 100%** on deliberately stale projects. |
| [One implementer for one bounded fix](INITIAL.md#bounded-implementation) | On 100 issues, enabling parallel work dropped passes **83 → 59** and raised minutes per task **17.5 → 27.8**. Across five benchmarks the decline was significant, though parallel work helped on LoopsBench. On 50 separate app builds, Opus teams cost **2.2× to 5.1×** without a statistically reliable gain. |

### What I would stop paying for by default

| Technique | Evidence and limit |
| --- | --- |
| [Short review without execution or a second pass without notes](INITIAL.md#empty-second-passes) | A short Claude review approved **17/17**, identified zero defects and led to one repair and one new error. A no-note pass changed **0/17**. The full review loop is a separate method. |
| [Generic personas and reasoning phrases](INITIAL.md#personas-and-trigger-phrases) | Five controlled persona entries showed no consistent gain. One irrelevant role lowered correctness **92.2% → 67.1%**. A certainty prompt consumed **1.3–1.9×** the reasoning without improving success. |
| [Unchecked generated project files](INITIAL.md#generated-instructions) | Two benchmarks saw inconclusive declines of about **0.5 and 2 points** with **20% and 23%** higher costs. Self-generated skills lost **8.1–11.5 points** in three other setups. |
| [A blanket instruction to write a test](INITIAL.md#test-writing) | GPT-5.2 resolved **359/500** in both conditions. API calls rose **5.5%** and output tokens **19.8%**. Specify the failure the test should detect. |

### Leads outside coding

| Technique | What the external research found |
| --- | --- |
| [Specify scope and use precise terms](INITIAL.md#scope-and-terminology) | GPT-5.4 rubric coverage went **46.6% → 61.0%** for scope across 274 pairs and **32.5% → 39.1%** for terminology across 45 pairs. |
| [Turn numerical rules into executable checks](INITIAL.md#executable-rules) | AuditFlow joint accuracy went **17.9% → 82.1%** with deterministic checks on 67 financial reporting cases. |
| [Require support for each claim](INITIAL.md#citation-guidance) | On 50 queries, citation recall went **64.5% → 69.6%**, precision **87.6% → 91.0%**. Overall quality stayed at **52.6**. |

## 🧪 What the December tests changed

- **Eight of nine revisions that introduced a new problem also fixed one.** Across 30 additional patches, 12 improved, 4 worsened and 14 tied. The net advantage was inconclusive. [Paired revision data](RESULTS.md#revision-quality)
- **Specialist agents found problems the general reviewers missed.** Four general reviews found 17 confirmed issues rated medium or higher. Six specialist reviews added 38 more, including one critical and ten high-severity issues. [Review design](RESULTS.md#review-coverage)
- **Changing the verifier’s assignment changed its decisions.** Haiku rejected zero of 85 claims under the original brief and eight under a stricter one. A rejection still needs justification. [Verifier comparison](RESULTS.md#verification-brief)

## 🔬 Can a cheaper model keep up with a stronger one?

I chose Haiku 5.5 because it was inexpensive and I expected it to trail GPT Sol 6.2 on its own. I wanted to see how close Haiku could get with [my workflow](METHODS.md#how-i-set-up-haiku).

**Both workflows used multiple agents.** I assigned Haiku’s roles and checks. Sol chose how to divide the same assignments in Codex. It ran at **Ultra** with **29 sub-agents for N1**, **3 for N2** and **8 for N3**.

| Task | How I set up Haiku | What the workflow delivered |
| --- | --- | --- |
| [N1 · Review code](RESULTS.md#historical-code-review) | Split the search by type of defect. Have other agents test the findings and look for missed cases. | Haiku found **all 11 known defects Sol found, plus one more**. That’s 12 of the 13 defects maintainers later fixed. |
| [N2 · Research a question](RESULTS.md#research-comparison) | Divide the question into five areas. Check claims against sources, challenge the findings and combine them. | **41/45** Haiku claims had full support, compared with **43/44** for Sol. Coverage fell short. Haiku had 7 important findings unique to its answer and Sol had 16. |
| [N3 · Read eight annual reports](RESULTS.md#filing-extraction) | Assign one reader per report. Have separate agents check the evidence, then recheck edited values. | Haiku matched Sol on **all 16 material weaknesses**. After my spot check, Haiku got **155/168** details right and Sol got **164/168**. |

**What I learned.** Haiku kept up on finding known problems. It struggled more with research coverage and the meaning of dates. In N3, every quote matched the source, yet Haiku used the assessment date four times for when a problem was first identified.

I ran each task once per workflow. I didn’t run Haiku on the same tasks with just the original instructions, so I can’t isolate how much my setup added. I also couldn’t compare total costs.

[Three-chat example](METHODS.md#try-it-in-three-chats) · [How I scored the work](RESULTS.md#testing-the-workflow) · [Why the N3 score changed](RESULTS.md#spot-check)

## 📖 How to read this repo

| If you want to… | Start here |
| --- | --- |
| See what I learned from my own work | [Techniques from my experiments](PRACTICES.md) connects each decision with its results and limits. |
| Explore the original research plan | [Browse the 37 techniques by task](CATALOGUE.md), with practical examples and related research. |
| Adapt one of my workflows | [Find the instructions, roles and checks](METHODS.md) I used. |
| See what helped and what cost extra | [Read the initial findings](INITIAL.md) from published research and my first replay. |
| See what happened when I tested the advice | [Explore the experiments](RESULTS.md), including the inconclusive results. |
| Trace a result to its source | [Look up an evidence entry](EVIDENCE.md) by model, technique or ID. |
| Recalculate the published counts | [Run the offline checks](DATA.md#run-the-checks) with Python 3.10 or newer. |

## 📋 Evidence limits

The 375 entries are results extracted from external sources. One study can contribute several entries. I report my experiments separately. The practical examples illustrate how to use a technique. I haven’t tested every example.

I rated 11 entries directly applicable to my setup. In a blind regrade of 30 entries, the outside reviewer agreed with 19 of 30 applicability ratings for each tool (κ = 0.23 for Claude and 0.20 for Codex). Only one of the 11 direct entries was in that sample. Four direct entries lack a required checker proposal. [How I graded the evidence](DATA.md#reading-the-ledger) · [Review gaps](DATA.md#consistency-checks) · [Source corrections](DATA.md#source-checks-and-corrections)

### 📄 License

My original research, writing and data are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). My code uses the [MIT License](https://opensource.org/license/mit). Third-party material retains its own terms. See [LICENSE](LICENSE) for attribution and scope.
