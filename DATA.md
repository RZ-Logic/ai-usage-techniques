# 🔎 Data and reproducibility

[README](README.md) · [My techniques](PRACTICES.md) · [Methods](METHODS.md) · [Initial findings](INITIAL.md) · [Experiments](RESULTS.md) · [37 techniques](CATALOGUE.md) · [375 entries](EVIDENCE.md) · **Data & checks**

## What is included

The private research snapshot is commit `0b80640` (December 13, 2026). Its parent `a6d0aa2` records the Sol settings, corrected N3 spot-check count and the verification rule adopted on December 11. The [monitored pilot](METHODS.md#batched-verification) now uses five checks and targeted second passes in batches. Commit `0b80640` records eight public ledger corrections in `stage-d/revision-log.md` §7. The experiments in this snapshot ran through December 12. The [red-team test](RESULTS.md#red-team-after-a-strong-review) ran on December 13 as a separate addition; its records are not in commit `0b80640`. The raw workspaces, conversations, answer keys and private run records remain outside this edition.

[My techniques](PRACTICES.md) groups decisions and lessons by task. Several come from the same experiment. The [37 techniques](CATALOGUE.md) are the original research topics. Links between the two show where a lesson applies. The [375 entries](EVIDENCE.md) count external research records only.

| File | Unit | Use |
| --- | --- | --- |
| [topics.json](data/topics.json) | 37 topics | Original plan ID, short name, application, current-at-start flag, entry count and an everyday example |
| [ledger.json](data/ledger.json) | 375 entries | Topic, original row ID, comparison, sample, metric, result, model, publication, location, limitations, ratings and review records |
| [revisions.json](data/revisions.json) | 30 tasks | Original and revised defect-group counts plus retained, removed and introduced groups |
| [paired-reviews.json](data/paired-reviews.json) | 6 review jobs | Per-reader counts, sample sizes, accepted groups and estimated differences at two severity thresholds |
| [redteam-patches.json](data/redteam-patches.json) | 30 patches | Anonymous red-team and plain-check counts of new verified groups per patch under the prespecified, regrouped and run-only rules, with the review's approval and verified-defect flags |
| [filing-grades.json](data/filing-grades.json) | 168 paired fields | Blind Haiku and Sol grades, judgment flags, sampled fields and amended grades |
| [verify.py](verify.py) | Offline check | Check the evidence links and review records. Reproduce topic coverage, grade counts, paired review estimates and intervals, revision totals, the primary sign test, N3 scoring changes and every red-team comparison. |

### Run the checks

Run this in the directory containing `verify.py` with Python 3.10 or newer. Only the standard library is required.

```sh
python verify.py
```

Expected output includes `37 topics`, `375 records`, `217 recorded | 72 missing | 86 outside required set`, `19 personal entries | 20 linked research topics`, `12 better | 4 worse | 14 tied`, `p = 0.076813` `N3 after spot check | Haiku 155 | Sol 164` and `Red team | 4 ahead | 1 behind | 25 tied | p = 0.375 | groups 15 to 11`. The script also checks the proposal types, the two ways of counting uncertain applicability, links between techniques and results, and both N3 date scenarios. It cannot rerun model calls, inspect the private review records, verify the original grading judgments or reconstruct the full development environments.

### Build and test the interactive guide

[GitHub Actions](https://github.com/RZ-Logic/ai-usage-techniques/actions/workflows/ci.yml) runs the calculations on pull requests and pushes to working branches, including `main`. It compares the 37 topics and 375 evidence records with the Markdown pages, checks internal links and builds the guide from the same checkout. The browser tests cover navigation, search, filters and expandable sections at desktop and phone widths. Only a successful run on `main` can publish the tested files to GitHub Pages.

To reproduce the site checks locally, use Python 3.14 in a virtual environment and run these commands from the repository root.

```sh
python -m pip install -r tools/requirements.txt
python tools/build.py
python -m playwright install chromium
python tools/smoke.py
```

Open `_site/index.html` to preview the result. The build reads the public Markdown, JSON and assets and uses `tools/site-shell.html` for navigation and search. The checks run without model calls. They check internal references and the recorded source URLs, but do not fetch papers or regrade the research.

### How the exports were built

- The 37 topic IDs come from section 5 of the study plan. The short names, application notes and practical examples were written for this edition. The examples are separate from the recorded comparisons. Seven IDs had been marked current before evaluation.
- The main ledger combined 117 initial entries and 258 from the broader search. The export retains one row per original ID and uses the first code in the original topic field for indexing. H3, the personal failure log, had no primary entry. A topic can include indirect or descriptive evidence and several results from one paper. Counting entries does not measure how much a technique helps.
- The grade and applicability fields retain the original judgments. Each entry has a `consistency_check` field. The optional `applicability_flag` identifies uncertainty recorded during grading, and `review_note` explains selected corrections or gaps. The [source corrections](#source-checks-and-corrections) cover eight rows. Some records have only a publication identifier and location.
- The revision export uses the primary task table. It compares the sets of defect groups within each task, stores only counts and replaces the original task identifiers with P01–P30. A recorded zero on an unchanged patch can reflect the study’s tie policy. It cannot establish that the patch was free of errors.

### Paired review calculations

The [six job records](data/paired-reviews.json) come from the final per-job scoring tables for December 3–7. Each job used one Claude round (seven finders, three verifiers and a synthesis) and two Codex reads on the same snapshot. The export omits repository names, paths, individual findings and reviewer conversations. [Results by job](RESULTS.md#results-by-job)

- Each reader’s `_only` block counts groups unique to that reader. At medium or higher, start with `accepted`. Add the unjudged count (`found` minus `judged`) multiplied by the reader’s accepted fraction on that job.
- `high_plus` counts the subset rated high or higher. The original scoring kept individual decisions for judged groups and applied the medium-or-higher rate only to unjudged groups. The export includes the resulting `high_plus_estimate` from the scoring table. The checker uses those estimates directly because the public counts do not identify which high-severity items received individual rulings.
- `codex_extra` adds the estimated first-Codex-only count to `both_codex_only`, the groups found by both Codex reads and missed by Claude. At medium or higher, `projected_codex_1_only` is the estimated first-read-only count minus the number individually accepted.
- `claude_minus_codex_2` compares the extra coverage each would provide after the first Codex read. Subtract the estimated second-Codex-only count from the estimated Claude-only count. Anything both found cancels. Positive values favor Claude.
- The original analysis rounded each job’s differences to two decimal places before averaging. Each job has equal weight. The 90% interval uses the sample standard deviation across jobs and a Student’s t multiplier of 2.015 with five degrees of freedom. It does not separately account for uncertainty in sampled acceptance rates.

**Limits.** The sampling code changed after the pilot. The pilot produced the same scores on rerun, but retaining it makes this an amended analysis. Claude agents scored masked reports. Some intent rulings used model assistance. A separate check of job 2 accessed reproduction materials, so complete isolation of the checks is unverified. All 24 recorded votes on that job matched the submitted rulings. Codex memory settings were incompletely recorded.

### Workflow settings

The corrected N1 and N2 reports record GPT Sol 6.2 at Ultra with 29 sub-agents for N1 and 3 for N2. The N3 report records Ultra with 8 sub-agents. The person who ran the tests supplied these counts. The offline checker cannot verify the run settings. [Run details](RESULTS.md#testing-the-workflow)

### Filing grades

Each object in [filing-grades.json](data/filing-grades.json) represents one field in one report. F1–F11 refer to the report. MW1-M1 through MW1-M5 refer to five facts about the first weakness, and so on. M5 asks when the weakness was first identified. The data contain grades only. This experiment is separate from the 375 external entries.

- `blind` lists Haiku first and Sol second, following the N3 report’s label mapping. `judgment` records whether Qwen flagged more than one plausible reading.
- `check` is the numbered item on the two-report spot-check sheet. It appears only on sampled fields. Check 5 covers three fields. `revised` records both grades when at least one changed. Otherwise the blind grades stand.
- The spot check changed **5 of 18 numbered checks** and **7 of 20 field pairs**. The recorded totals are **155 correct for Haiku and 164 for Sol**.
- Each [date scenario](RESULTS.md#spot-check) starts from those recorded grades. Restoring the four f07 M5 pairs to the blind grades gives **159 and 160**. Separately, applying the first-identification rule to f08 would change three Haiku M5 grades from missed to correct and leave Sol unchanged, giving **158 and 164**. This second scenario is an inference. I did not spot-check f08. Neither scenario changes the exported grades.

## Reading the ledger

| Grade | Design category | Entries |
| --- | --- | ---: |
| A | Controlled comparison under the project rubric | 290 |
| O | Observational or otherwise uncontrolled measurement | 79 |
| B | Specific practitioner report meeting the rubric | 0 |
| C | General claim or narrative evidence | 6 |

Design and applicability were judged separately. A controlled comparison can still be on a different task, use a different model, or show a negative result. The original applicability ratings considered the model family, environment, kind of task, tools and available context. Eleven entries from six sources were classified as direct for the original setup. Ten concerned coding, and the writing result showed no clear gain.

**How often did an outside reviewer agree?** Codex independently regraded a random sample of 30 entries without seeing the original decisions. Agreement on applicability was low after allowing for chance. Only [one of the 11 direct entries](evidence/O1.md#c2b-dc-02) was sampled. The figures below describe the full sample and cannot establish reliability within the direct group.

| Judgment against final ratings | Agreement | Cohen’s κ | 95% bootstrap interval |
| --- | ---: | ---: | ---: |
| Study design | 25/30 | 0.634 | 0.309 to 0.911 |
| Applicability to Claude | 19/30 | 0.225 | −0.169 to 0.560 |
| Applicability to Codex | 19/30 | 0.197 | −0.186 to 0.538 |

The wider search logged 135 source reads, five complete and 130 partial. A targeted passage can settle a specific comparison but leave other limitations unresolved. The cited papers in [Initial findings](INITIAL.md) provide the relevant primary sections. The entire index has not been independently re-extracted. A source can have multiple identifiers, and several outcomes can depend on the same run. Do not pool the percentages or treat 375 as the number of independent studies.

### Consistency checks

The protocol called for a second reading of 289 entries. These include revisions to earlier ratings, sources with mixed design grades before adjudication and entries marked uncertain. The groups overlap. For 217 entries the checker proposed at least one judgment. A design-grade proposal alone tells us nothing about whether the checker agreed on applicability.

| Consistency check | Entries | What the record establishes |
| --- | ---: | --- |
| Design grade only | 137 | The checker proposed a study grade only. |
| Applicability only | 42 | The checker proposed an applicability rating for at least one tool. |
| Design and applicability | 38 | The checker addressed both dimensions. |
| Proposal missing | 72 | The entry required a proposal and the archive has none. |
| Outside required set | 86 | The protocol did not require a proposal for this entry. |

**When applicability was uncertain.** The original script recognized 140 entries with an individually named applicability concern. Of these, 38 had an applicability proposal, **35 had only a design-grade proposal** and 67 had no proposal. That leaves 102 without an applicability proposal. The script skipped grouped field names. Including those adds five entries, giving 145 total, 41 with an applicability proposal, 36 with a grade only and 68 with none. In the export, `Individual field` reproduces the original count and `Grouped fields only` identifies the five additions.

**The 11 direct entries.** One had an applicability proposal, three had a design-grade proposal only, three fell outside the required set and four lacked a required proposal. The four missing records concern stale instructions in [Claude](evidence/C8.md#c1b-st-01) and [Codex](evidence/C8.md#c1b-st-02), plus two team comparisons, [C2b-VA-01](evidence/O1.md#c2b-va-01) and [C2b-VA-02](evidence/O1.md#c2b-va-02). The lead later retained those ratings for feature work. The separate blind regrade above used a different sample.

### Source checks and corrections

These eight rows have corrected public summaries or source locations. The design totals above preserve the archived ratings. Under the amended grading rule, grade A requires a same-task or randomized comparison, a named baseline, a sample size and a numerical effect or values for both conditions.

- **Repair plans.** The [study’s dataset section](https://arxiv.org/pdf/2604.12147v3#page=4) gives 497 issues. The earlier extraction listed 500. [Figures 5 and 7](https://arxiv.org/pdf/2604.12147v3#page=7) supply counts for all four models. GPT-5 mini resolved 245 issues with no supplied plan, 230 without a reproduction step, 124 without validation and 280 with a full plan. The [incomplete plan entry](evidence/S4.md#a1-pc-01) flags a one-issue discrepancy in DeepSeek-V3’s chart. [Full plan entry](evidence/S4.md#a1-pc-02)
- **Instructions against agreeing too readily.** [SWAY v1, Figure 5](https://arxiv.org/pdf/2604.02423v1#page=8) shows that a direct instruction increased Llama 4 Scout’s sensitivity at medium commitment and reduced it at high commitment. The text gives numbers for a separate counterfactual prompt. I withdrew the chart estimates and kept the [direction of the effect](evidence/V4.md#c1c-sw-01). This row retains its historical A. Applying the numerical rule to this row alone would move it to O, giving 289 A, 80 O and 6 C.
- **Comparing several approaches.** [Appendix P](https://arxiv.org/pdf/2608.01347v6#page=36) reports aggregate success of 96.5% with the baseline prompt and 95.2% with branching. The study included 821 baseline and 878 branching runs. Of 225 paired blocks, 26 favored the baseline and 13 favored branching. Those 39 determine the sign test. [Branching comparison](evidence/S1.md#a1-pw-01)
- **Asking for certainty.** The [separate certainty comparison](evidence/S1.md#a1-pw-02) measures extra reasoning and tool use. The paper gives the median increase in calls after success in [Appendix G](https://arxiv.org/pdf/2608.01347v6#page=30). The 96.5% rate belongs to the branching comparison. The original certainty row’s baseline cell was blank.
- **Parallel coding agents.** [PDF Table 2, p. 7](https://arxiv.org/pdf/2610.10263v1#page=7) reports the results for [SWE-Verified](evidence/O1.md#c2b-dc-01), [LoopsBench](evidence/O1.md#c2b-dc-02) and [NL2Repo](evidence/O1.md#c2b-dc-03). The earlier index cited Table 3. The three pass-rate comparisons are unchanged.

## Study record map

The following are source identifiers for readers working from the original archive. The public documents above carry the corresponding methods and results.

| Archive record | Main question |
| --- | --- |
| `PLAN.md` §5 and `stage-d/DECISION-TABLE.md` §5 | Which techniques were candidates and which were already in use? |
| `stage-d/ledger-graded.csv`, `RUBRIC.md`, `KILL-LIST.md` | How were external comparisons recorded and interpreted? |
| `stage-d/PROTOCOL.md` §§6–9, `stage-d/_scratch/checker/proposals.jsonl` and `stage-d/_scratch/revision/rv02_checker_coverage.py` | What did the checker propose and how were uncertainty flags counted? |
| `stage-d/agreement-codex.json` (final ratings) and `stage-d/revision-log.md` §7 | How often did the blind reviewer agree and which eight entries did the public edition correct? |
| `stage-b/v2/arms/BARE-ARM.md` §3b and `review/REVIEW-TEST.md` §§1–5, 8 | How were 17 patches selected and what happened in the original replay? |
| `register-tests/revision-check/results/per-task.csv` | Which groups were present before and after revision? |
| `register-tests/replay-trio/RESULT.md` §6 and its `results/main-versions.csv` and `results/main-fixers-usage.csv` | How many tasks favored high effort, how many patches had a defect and how many tokens did each setting use? |
| `register-tests/review-size/RESULT.md` and its `run/defects-M1.csv` and `run/defects-M2.csv` | Which issues did the specialist and general reviews find separately and together? |
| `register-tests/` and `stage-d/REGISTER.md` §4a | Which ranked tests ran and which remain open? |
| `followup-review-pair/` | How were roles, batch size and incremental findings evaluated? |
| `followup-review-pair/paired-test/` · `jobs/<n>/table.json` for jobs 1–6 and `SERIES-OUT.json` | Which job counts and rounded differences produced the paired estimates? |
| `followup-review-pair/STEPA.md` and `batching-test/run/usage.json` under that folder | What did the second reviewer change, and how much did the first verification stage cost? |
| `followup-review-pair/CHECK-RULE.md` and `batching-test/RESULT.md` under that folder | Which procedure was adopted and which version did the batching comparison test? |
| `haiku-vs-sol/run/judge/verifier-technique.md` and `haiku-recheck-summary.md` in the same folder | How did the brief change? Which of the 85 verdicts changed category? |
| `haiku-vs-sol/run/HAIKU-BRIEF.md` (arm H), `haiku-vs-sol/n1-scoring/RESULT.md` and `haiku-vs-sol/n2-research/RESULT.md` | How was the Haiku review set up? Where did it keep up with Sol, and what did the research workflow miss? |
| `haiku-vs-sol/n3-filings/` · `PLAN.md`, `TASK.md`, `Judge/grading.md`, `SPOTCHECK.md`, `RESULT.md` | Which grades changed on the eight reports and how sensitive was the comparison to one date? |
| `register-tests/redteam-slot/` · `PROTOCOL.md` (v1, hashed before launch), `RESULT.md` and `results/score.json` | Did a red-team critic find more than a plain check after a strong review? (December 13, separate from `0b80640`) |

### Additional project records

The [communication pilot](RESULTS.md#checking-the-grader) comes from separate study records, the v0.2 analysis dated December 12 and the v0.3 protocol. The [lessons from other projects](RESULTS.md#lessons-from-other-projects) draw on the review records for two courses, the calibration decision in ICFR Agent Evals, the version 4 benchmark report review and the AI Reel Generator build notes. These are project observations. The offline checks cover the exported data only.
