# 📊 Initial findings · November 2026

[README](README.md) · [My techniques](PRACTICES.md) · [Methods](METHODS.md) · **Initial findings** · [Experiments](RESULTS.md) · [37 techniques](CATALOGUE.md) · [375 entries](EVIDENCE.md) · [Data & checks](DATA.md)

The first round produced three coding procedures, four practices I would avoid as defaults and three leads outside coding. The patch replay was my experiment. The other quantitative comparisons below come from external research. The decisions are my interpretation of what to carry forward.

## What helped

### Outside review

**My replay.** I replayed 53 tasks from one trip-planning repository. The generated patches passed the hidden checks on 46 tasks. A privacy screen excluded six passing tasks because the finding or patch contained a street address. I randomly sampled ten of the remaining 40 with a fixed seed and included all seven failures. The three review setups saw the same 17 patches.

| First review | Approved | Flagged | Defects specific to the generated patch that reproduced |
| --- | ---: | ---: | ---: |
| Claude Opus 5.5, high, short response | 17 | 0 | 0 |
| Muse Wonder, extra high | 14 | 3 | 1 |
| Codex Sol 6.2, ultra | 2 | 15 | 11 |

**What the revision fixed.** All 21 claims in the Codex notes reproduced. One described a design difference. Of the 20 defects, 11 were specific to the generated patches and nine also occurred in the historical fixes. The revision removed eight from the first group and six from the second on the checked inputs. Two apparent repairs later failed on related inputs. Codex’s own notes supplied the entire list of known defects. The 14 repairs tell us how often the revision addressed problems Codex identified. Other defects could have gone undetected.

**What the revision broke.** The revision introduced six new wrong results on five of the 15 patches it changed. The same Codex reviewer checked the revisions in two new sessions with the review labels hidden. It identified five of the six. A rerun of an example it flagged in the Claude-note version exposed the sixth in the Codex-note version. The hidden checks caught just one. Across both rounds of review, seven of the ten selected passing patches had at least one defect absent from the historical fix.

**Decision.** Request a specific example, check its behavior before the change, and compare the revision with the original on that example and nearby cases. In the experiment the reviser actually received the notes before verification. The added verification step is a recommendation. Effort, batching, access and model family varied across reviewers.

[Revision procedure and worked example](METHODS.md#one-revision) · [December follow-up on different patches](RESULTS.md#revision-quality)

### Standing instructions

**Published results.** In the [stale-command study, Table II and RQ2](https://arxiv.org/pdf/2611.09802), eight tasks ran five times each per condition. Correcting a command reduced Sonnet 5.5’s obsolete-path use from 40/40 to 0/40. The first check ran no tests in 19 stale runs and zero corrected runs. The final fixes passed 40/40 in both groups. The mean of the per-task median tool calls fell from 7.8 to 5.8. The authors called this last finding exploratory because it did not remain significant after correction for multiple comparisons.

A separate [conflict study, sections 5.3–5.5](https://arxiv.org/pdf/2610.30571) planted stale instructions in 40 projects. One instruction asked the agent to prefer existing code when it conflicted with documentation and report the conflict. Codex’s test pass rate rose from 78.8% to 100%. The setup deliberately made the documentation wrong. A valid new requirement can also conflict with old code.

**Decision.** Check the commands, paths and conventions that the current task will actually use. My original notes identified Immi-OS as a candidate for this maintenance. That observation says nothing about its present state. [Stored comparisons](evidence/C8.md#c1b-st-02)

### Bounded implementation

**Published results.** In the [concurrent coding study, section 4.1 and PDF Table 2](https://arxiv.org/pdf/2610.10263v1), Claude Code with Opus 5 ran each task once per condition. Across all five benchmarks combined, enabling parallel agents significantly reduced the share of tasks solved (Holm-adjusted *p* = 5.08 × 10⁻⁷).

On 100 SWE-bench Verified issues, sequential work solved 83 and parallel work solved 59. Average time rose from 17.5 to 27.8 minutes. On 150 RepoZero code migration tasks, success fell from 42.7% to 26.7%. Two smaller benchmarks went the other way. Parallel agents solved six of 28 LoopsBench tasks versus two sequentially, and 17 of 26 NL2Repo tasks versus 15 sequentially.

On [50 Vibe Code Bench apps](https://www.vals.ai/blogs/multi-agent-vibe-code-bench), Opus 5.5 teams cost 2.2× at medium and 5.1× at maximum effort at the study’s list prices. The paired score changes were −0.3 and +3.4 points, both inconclusive. In the same study a different model, Sol at medium effort, gained 7.3 points with a team.

**Decision.** Keep one owner on a contained implementation. Test independent review and parallel evidence collection separately. [My review experiments](RESULTS.md#review-coverage)

## Defaults to drop

### Empty second passes

**My replay.** The short Claude reviewer had a 30-word reason limit and could run nothing. It approved all 17 patches. Revision from those notes changed three patches, removed one known defect and introduced one wrong result. The no-note revision changed zero patches. The original, no-note and Claude-note versions each passed 10/17 hidden checks. The Codex-note versions passed 9/17 despite removing more known defects.

**Decision.** Give a fresh reviewer something concrete to test. An approval count or a second generation by itself told me very little here. [The full workflow](METHODS.md#whole-repository-review) gives agents separate jobs and execution access.

### Personas and trigger phrases

**Research review.** The five controlled entries on generic personas gave no reliable general advantage. One [12-task coding study, Table 1](https://arxiv.org/pdf/2607.17420) found that an unrelated librarian persona lowered Opus 4.8 mean correctness from 0.922 to 0.671. The estimated effect depends on model and role. [Entries](evidence/S1.md#c1a-ps-03)

In a [coding experiment with six open-weight models, sections 3–5](https://arxiv.org/pdf/2608.01347v6#page=3), asking for greater certainty used **1.3–1.9× as many reasoning tokens** without a demonstrated improvement in task success. All six models made more tool calls after the visible tests passed. [Certainty prompt](evidence/S1.md#a1-pw-02) · [Separate test of comparing several approaches](evidence/S1.md#a1-pw-01)

**Decision.** Specify the job, evidence and deliverable. A verifier who has to demonstrate an error has a concrete assignment. Calling the same reviewer an expert adds no such check.

### Generated instructions

**Published results.** In [Evaluating AGENTS.md, section 4.2](https://arxiv.org/pdf/2602.11988), model-generated context files changed average resolution by −0.5 points on SWE-bench Lite and roughly −2 points on CTXbench. Neither difference was conclusive. Cost increased 20% and 23%. When researchers removed the other documentation, the generated file instead gained 2.7 points.

In [SkillsBench, Table 6](https://arxiv.org/pdf/2602.12670), self-generated skills lost 8.1, 11.3 and 11.5 points in three configurations. One comparison had unmatched conditions. The same paper reported gains for curated skills. [Generated files](evidence/C3.md) · [Curated skills](evidence/C2.md)

**Decision.** Review generated instructions line by line. Check the claims against the project, then measure the change on a recurring task.

### Test writing

**Published result.** In the [agent-generated tests study, Tables 7–8](https://arxiv.org/pdf/2602.07900), GPT-5.2 resolved 359/500 issues in both conditions. The instruction helped on 27 and hurt on 27. API calls rose 5.5% and output tokens 19.8%.

**Decision.** Name the regression and require a test that distinguishes the two versions. The paper encouraged test writing. My [December experiment](RESULTS.md#effort-and-test-first-instructions) asked for red/green test-driven development, a different intervention.

## Leads outside coding

### Scope and terminology

[Wen and colleagues, Tables 1 and 3](https://arxiv.org/pdf/2610.39413) removed details from research questions. GPT-5.4 with tools covered 46.6% of the rubric on versions without scope and 61.0% on complete questions, with 274 ResearchQA scope variants. With 45 DeepResearch Bench variants, the corresponding terminology comparison was 32.5% to 39.1%. The outcome was model-judged coverage. The experiment cannot show that every fact was correct.

**Application.** State the jurisdiction, date window, exact technical terms and exclusions before dividing a research question. [Research protocol](METHODS.md#source-backed-research)

### Executable rules

[AuditFlow v1, section 5.3 and Figure 4a](https://arxiv.org/html/2606.03031v1) evaluated 67 FinMR cases with GPT-5.5. Removing deterministic checks reduced joint audit accuracy from 82.09% to 17.91%. Invalid outputs rose from 1.49% to 35.82%. This compares two versions of the same verification system. It is a stronger claim than simply asking an assistant to check its arithmetic.

**Application.** State the rule, bind it to the correct source fields, recompute it and save the exceptions. The performance difference belongs to this benchmark. [Calculation procedure](METHODS.md#numerical-analysis)

### Citation guidance

[AI-Q, section 7 and Table 3](https://aclanthology.org/2026.emnlp-main.1681.pdf) tested two separate changes on the same 50 English research questions.

| Input to the final writer | Recall | Precision | Quality |
| --- | ---: | ---: | ---: |
| Original system | 64.5% | 87.6% | 52.6 |
| Explicit guidance to use supported claims | 69.6% | 91.0% | 52.6 |
| Source snippets in place of synthesized notes | 69.7% | 94.1% | 52.4 |

**Application.** The initial finding concerned the guidance row. The snippet row tests a different handoff. Neither comparison measures the two changes together. Check the final wording and separately look for evidence the writer missed.

[Continue to the December experiments](RESULTS.md)
