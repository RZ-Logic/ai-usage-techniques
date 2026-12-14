# 🧪 December experiments

[README](README.md) · [My techniques](PRACTICES.md) · [Methods](METHODS.md) · [Initial findings](INITIAL.md) · **Experiments** · [37 techniques](CATALOGUE.md) · [375 entries](EVIDENCE.md) · [Data & checks](DATA.md)

The December 2–7 series contains seven completed tests from the original ranked list plus three tests of review design. The verifier brief and three tests of my Haiku workflow came later. A red-team test followed on December 13. Some tests reused patches and review records.

[Testing the workflow](#testing-the-workflow) · [N1 Code review](#historical-code-review) · [N2 Research](#research-comparison) · [N3 Document extraction](#filing-extraction) · [N3 spot check](#spot-check)

## Experiment register

| Original rank or study | Test | Decision from the evidence |
| --- | --- | --- |
| 1 | [One revision after outside review](#revision-quality) | Net advantage inconclusive. Check for new errors. |
| 2 | Predict which tasks will pass | Collection was ongoing at the snapshot. No scored conclusion here. |
| 3 | [Replay without selected memory rules](#memory-and-enforcement) | Too few clean trials to justify removing the rules. |
| 4 | [High versus medium effort](#effort-and-test-first-instructions) | I kept high effort. Medium used 18% fewer weighted tokens but had nine more patches with detected defects. The primary result fell short of the statistical threshold. |
| 5 | [Standing communication preferences](#checking-the-grader) | The first pilot stopped at a grader check. The revised study is separate and has no result in this edition. |
| 6 | Human review of a plan | No replay. An automated substitute would change the intervention. |
| 7 | [Specialist and general reviews](#review-coverage) | I kept the specialists. Their reviews added 38 confirmed issues to the 17 found by the general reviews. |
| 8 | [Fresh reviewer versus outside reviewer](#reviewer-comparison) | Codex ahead under the primary definition. Sensitive to the scoring rule. |
| 9 | [Add a red/green TDD instruction](#effort-and-test-first-instructions) | Unresolved. The scorer missed too many known problems. |
| 10 | [Mechanical check versus a loaded rule](#memory-and-enforcement) | Both passed the configured checks. The actual number of passing tests remains unverified. |
| Review design | [Two finders versus five](#review-coverage) | Retain five in this workflow pending stronger evidence. |
| Review design | [Batches versus one claim per verifier](#batched-claims) | Pilot only. |
| Review design | [One internal round plus outside reads](#paired-reviews) | The methods found different problems. Keep independent coverage. |
| Review design | [Red team after a strong review](#red-team-after-a-strong-review) | Inconclusive. The red team led on four patches and the plain check on one. I keep one red-team critic and check every point. |

### Models used in my experiments

| Model | What it did |
| --- | --- |
| Claude Opus 5.5 | Revised patches in the [revision test](#revision-quality), reviewed the originals in the [reviewer comparison](#reviewer-comparison) and ran the critics and checkers in the [red-team test](#red-team-after-a-strong-review). |
| Claude Sonnet 5.5 | Rechecked 85 claims using the [stricter verification brief](#verification-brief). |
| Claude Haiku 5.5 | Ran as the lead and every agent preparing answers for [code review, research and document extraction](#testing-the-workflow). |
| GPT Sol 6.2 in Codex | Reviewed patches as a single agent at Max in the [primary comparison](#reviewer-comparison). At Ultra it chose how to divide the work on [N1, N2 and N3](#testing-the-workflow). |
| Muse Wonder | Reviewed 15 patches in the [reviewer comparison](#reviewer-comparison). |
| Qwen 4.0 Max | Reviewed 15 patches in the [reviewer comparison](#reviewer-comparison). |

I give versions where the run records identify them. A grading result labeled only “Qwen” or “Muse” does not establish which version ran.

## Revision quality

**30 passing patches, one repository.** I used a different set from the 17 patches in the November replay. Codex reviewed the originals and Opus 5.5 revised once. Codex, Muse and Qwen then read both versions with the labels and the revision step hidden. Codex therefore supplied the revision notes and helped identify the defects used to score the result. On 17 tasks, both Codex reviews found at least one defect in the original patch.

Checkers tested the readers’ claims on the 22 changed patches. Eight unchanged patches counted as ties.

| Count | Original | Revised |
| --- | ---: | ---: |
| Defect groups | 60 | 41 |
| Groups present in both | 28 | 28 |
| Groups unique to that version | 32 | 13 |

The revision removed 32 groups and introduced 13. **Eight of the nine tasks with a new defect also had a repair.** Of those nine tasks, one ended with fewer defects overall, four had the same number and four had more.

Across all 30 tasks, twelve improved, four worsened and fourteen tied. The two-sided sign test on the 16 non-ties gave *p* = 0.0768, above the planned 0.05 threshold.

**How much did the checks matter?** A second checker assessed the 361 inputs where the two versions gave different outputs. Disagreements sent 140 to a third checker. Using only the first checker’s judgments gives 11 improvements, four regressions and 15 ties (*p* = 0.1185). In a separate analysis, adding the checkers’ own probes submitted on time gave 11 improvements and five regressions (*p* = 0.210). Both analyses reuse the same tasks.

No concurrent group revised without notes. The experiment cannot isolate the contribution of the review notes. [Task-level data](data/revisions.json)

**Why check the revision again?** In a separate check of Codex’s original findings, all 34 defect groups identified on the original patches had disappeared. On **six inputs spanning three defect groups on two tasks**, the checkers judged the original output correct and the revised output wrong. The checkers could tell the versions apart, and each input received one judgment. These counts are separate from the blind comparison above. [Revision procedure](METHODS.md#one-revision)

## Reviewer comparison

Codex (GPT Sol 6.2) and Claude Opus 5.5 each reviewed the same 30 original patches once as a single agent at Max under read-only instructions. Codex found 27 verified groups against Claude’s 14. Both had two-thirds of their individual claims verified, 28/42 and 14/21 respectively. Multiple claims can describe one problem.

**Prior exposure and scoring.** Codex had already read these patches twice with memory off. Claude agents wrote the patches, checked the claims and grouped the verified defects. The two vendors’ Max settings may differ in effort. This design cannot separate reviewer ability from prior exposure or the choice of checker.

| Counting rule | Codex ahead | Claude ahead | Tied | Two-sided p |
| --- | ---: | ---: | ---: | ---: |
| Prespecified rule for the Max comparison | 10 | 2 | 18 | 0.0386 |
| Exclude one disputed claim (post hoc) | 9 | 2 | 19 | 0.0654 |
| Require execution evidence on the stated input (post hoc) | 4 | 4 | 22 | 1.000 |

**How sensitive was the result?** I added the Max comparison after the Ultra comparison and set its rule before the Codex Max read. The study scored nine comparisons without adjusting for multiple testing. Even a Bonferroni correction for just two comparisons would lower the threshold from 0.05 to 0.025, which the Max result would miss.

Of the verified claims, 17 of 28 for Codex and four of 14 for Claude relied on judgment or a rewritten input. A later blind recheck upheld ten of the eleven such Codex claims behind its lead and disputed one.

**My decision.** Keep an independent Codex read for coverage on similar patches. Codex still led after excluding the disputed claim, although the result then missed the 5% significance threshold. Requiring execution on the exact input produced a tie.

**Other reviewers and settings.** On the same patches, Codex Ultra led Max on three, Max led on four and 23 tied. That leaves the value of Ultra unresolved. The primary Muse and Qwen comparisons against Claude each covered 15 patches and produced too few verified groups to rank the reviewers. The larger comparisons may have carried memory across sessions.

## Red team after a strong review

**Question.** After a strong review, does one extra critic told to argue against it find more new verified defects than a plain check of the same review? Both critics had the same inputs, model, effort and tools. Only the stance differed.

**Setup.** I reused the 30 patches and the Claude Opus 5.5 Max review from the [reviewer comparison](#reviewer-comparison). That review named 21 problems, and 14 held up when checked again for this test. It approved 18 patches outright. Eight Opus 5.5 critics at xhigh effort read the patches and the review without running code or editing files. The patches formed two packages of 15, and each arm ran twice on each package. The red-team critic argued against the review on every patch, even where it agreed. The plain critic checked the review and reported nothing where it found nothing. Checker agents checked every claim by running the code where they could, without knowing which critic made it.

**Decision rule, set before the run.** For each patch I counted new verified defect groups: groups with a verified claim from either of the arm’s two runs and no verified claim from the review. An exact two-sided sign test compared the arms over the patches where the counts differed. Calling a winner needed *p* at most 0.05 and all six alternative counts leaning the same way. The smallest split that reaches 5% is 6 to 0; larger splits such as 8 to 1 also qualify.

**Result: inconclusive.**

| Counting rule | Red team ahead | Plain check ahead | Tied | Two-sided p |
| --- | ---: | ---: | ---: | ---: |
| Prespecified rule | 4 | 1 | 25 | 0.375 |
| Any new verified group per patch | 3 | 0 | 27 | 0.250 |
| Claims verified by running code only | 3 | 1 | 26 | 0.625 |
| Independent regrouping | 4 | 1 | 25 | 0.375 |
| Package A alone | 2 | 0 | 13 | 0.500 |
| Package B alone | 2 | 1 | 12 | 1.000 |
| Patches with no verified review defect | 2 | 0 | 21 | 0.500 |

The [per-patch counts](data/redteam-patches.json) reproduce every row. Every alternative count leaned toward the red team. They reuse the same 30 patches: five differ under the prespecified rule and six under at least one rule. On the sixth, the arms tied 3 to 3 under the prespecified rule, while the run-only count favored the plain check 1 to 0. One package on its own met my rule for no difference.

**What each critic added.** Over the review alone, the red team found 15 new verified groups on nine patches. On the 18 patches the review approved outright, it found six groups across three patches. The plain check found 11 on six patches, including three groups on one approved patch. Together they found 20: six by both, nine by the red team only and five by the plain check only. Counting one run per package (post hoc), the red team found 10 to 11 and the plain check five to seven.

**Precision.** The red team made 93 claims and 26 were verified (28%). The plain check made 38 and 17 were verified (45%). The checkers found that 55 of the red team’s claims (59%) and 13 of the plain check’s (34%) described no defect or a failure that does not happen. The review’s own 21 claims had 14 verified (67%).

**Disputes.** Neither critic disputed any of the review’s problems, so neither argued away a real defect. Both also left standing the six review problems the checkers found were not defects. Told to argue against a strong review, the red team argued only by adding problems.

**Run to run.** The red team’s two runs on a package shared six of its 15 groups. The plain check’s shared one of 11. Pooling two runs therefore narrows the gap.

**Cost.** By reported API-equivalent cost, the red-team critics cost about 20% more than the plain ones. The red team made 2.4 times as many claims, so most of its extra cost landed in checking. Including the checks, it cost about 72% more. I split each checker folder’s cost in each round equally over the claims it checked there, the review’s included, and left out the regrouping cost (inferred). On that basis a new verified group cost about 1.3 times as much over both runs and about the same for one run per package (post hoc).

**One checker fault.** For one patch, scoring accepted none of the checker’s four attempts over two rounds: three wrote a quoted header the parser rejects, and one was voided under the path rule. Its 12 claims (six red team, five plain check, one review) count as not checkable; one claim on another patch was also not checkable, 13 in all. Read afterwards, all four excluded answers rated the 12 claims as problems already present before the patch (post hoc), so none would have been verified. No verified count, alternative count or verdict changes.

**My decision.** For output this is a win, but not a clear one. The red team found more on every count, at lower precision, and never attacked the review’s own points. I keep one red-team critic after a strong review and check every point it raises, because 55 of its 93 claims failed outright in this test.

**Limits.** One repository and 30 patches. Claude wrote the patches and the review, ran both critics and did the checking. The critics could not run code, and each arm had one stance wording. This tested code review only. I mostly use red teams on reports, readings and protocols, and those remain untested. At this size, a red team that found each defect twice as often as the plain check was declared the winner in only 24% of my pre-run simulations (inferred). A larger test would detect a difference more often; how large it needs to be depends on the underlying rates and the decision rule.

## Review coverage

**Use specialist agents alongside general reviewers.** In one repository review, six specialist reviews contributed **38 confirmed issues** the four general reviews missed. Those included one critical, ten high and 27 medium. The specialists found all 14 high or critical issues. The general reviews added seven medium-severity issues of their own.

| Review assignments | Confirmed issues rated medium or higher | Unique to this group |
| --- | ---: | ---: |
| Six code and data specialists | 48 | 38 |
| Four general reviewers | 17 | 7 |

Ten issues appeared in both groups, giving **55 distinct issues**. Each assignment includes findings raised by its verifier. I counted what each group contributed within the same recorded review.

**What the test established.** Relying on the four general reviews alone would have missed 38 of 55 issues (69%), beyond the 15% limit I set before scoring. Even the best of the 210 possible four-review combinations missed 19. I never reran the review with four agents covering all ten areas. The comparison leaves open how much of the gain came from specialization and how much came from more agents.

**Keep five finders for now.** On a different project, I kept five subject areas and two verifiers in every run. Five finders delivered eight and seven high-or-higher groups, compared with six in each two-finder run. Two finders missed the target at that severity. One rating change could reverse the decision. The first five-finder run had slightly different inputs. Across all four runs, verifiers rejected one of 135 submitted findings. A later check confirmed it was real. [Workflow configurations](METHODS.md#whole-repository-review)

The two-finder runs used 30–31% fewer tokens for search and verification than the second five-finder run. I estimated a 5–8% saving across a larger review workflow where search accounted for only 13–20% of token usage.

**Repeat the review.** On that same snapshot, a second five-finder run raised the combined count of medium-or-higher groups from 23 to 29. A second two-finder run raised it from 24 to 27. Each run found 22–24 of the 36 groups observed across all four runs (61–67%). Defects missed by every run remain unknown.

## Paired reviews

**Keep one independent Codex read alongside the Claude review.** I set the threshold at one additional medium-or-higher defect group per job. The lower end of the 90% interval cleared that threshold in the amended six-job analysis. Each job compared one full Claude review round and two separate Codex reads of the same repository snapshot. I gave the reviewers no results from the other reads.

| Estimated contribution per job | Mean | 90% interval |
| --- | ---: | ---: |
| First Codex read beyond the internal round, medium or higher | 28.67 | 13.73 to 43.61 |
| Same comparison, high or higher | 2.33 | −0.45 to 5.12 |
| Internal round versus a second Codex read after the first, medium or higher | 8.64 | −2.81 to 20.10 |
| Same comparison, high or higher | 0.42 | −0.07 to 0.90 |

### Results by job

The first Codex read added an estimated **10 to 53** medium-or-higher defect groups per job beyond Claude. The **median was 21**. Jobs 2 and 3 contributed **103 of 172** estimated additions, about 60% of the total.

| Job | Shared | Accepted | Projected | Total |
| --- | ---: | ---: | ---: | ---: |
| 1 (pilot) | 5 | 5 | 0 | 10 |
| 2 | 27 | 8 | 15 | 50 |
| 3 | 18 | 8 | 27 | 53 |
| 4 | 13 | 4 | 0 | 17 |
| 5 | 18 | 3 | 0 | 21 |
| 6 | 12 | 8 | 1 | 21 |
| **All six** | **93** | **36** | **43** | **172** |

**Shared** means both Codex reads found a group that Claude missed. **Accepted** counts groups unique to the first Codex read that passed individual adjudication. **Projected** estimates how many of the remaining first-read-only groups would pass at that job’s sampled acceptance rate.

For example, on job 3, both Codex reads found 18 groups that Claude missed. The first read alone found 35 more. All eight sampled groups passed adjudication, so the estimate gives credit to the other 27. Giving zero credit to all 43 projected groups across the six jobs leaves **21.50** additions per job.

The second Codex read helps distinguish shared findings from single-reader findings. The test did not include a second Claude round after the first. It cannot tell us whether switching models beats repeating Claude.

[Six anonymized job records](data/paired-reviews.json) · [Calculations and limitations](DATA.md#paired-review-calculations)

The sampling code changed after the pilot. Treat the six-job summary as amended. Applying the original pilot rule strictly leaves five eligible jobs, below the planned six. Excluding the pilot gives 32.40 extra groups per job for Codex. The high-severity result and choice of second reviewer remain open.

## Batched claims

**What a second checker added.** In an earlier review, the verifier and challenger agreed on whether a problem existed for all 80 claims. The challenger used 43% of the weighted tokens and rated 31 claims lower, one higher and 48 the same. Of the eight findings the verifier rated P0 or P1, the challenger rated six below P1. The [60 second checks using Haiku’s original brief](#verification-brief) came from a separate experiment.

**Measured first-stage saving.** On December 2, I compared 80 individual verifiers with 16 verifiers working in batches of four to six on the same 80 claims, using the earlier verification brief. Usage fell from 36.357 million to 16.566 million weighted tokens. From the unrounded counts, batching used 45.56% of the individual total, **a 54.44% saving**.

**Projected cost under the earlier rule.** The escalation rule flagged 50 claims after batching and 39 after individual verification. The projection assumed one second checker per escalated claim. Those checks never ran. At 0.454 million weighted tokens per extra check (the observed single-claim average) or 0.65 million (the planning estimate), batched usage would reach **73–80%** of individual usage before adjudication and audit costs.

**Adopted December 11.** The [amended pilot](METHODS.md#batched-verification) combines a five-check brief with batched second passes that address specific questions. Its total cost and error rate remain unmeasured.

**Severity shifted.** Batches rated 13 claims lower, one higher and 66 the same. The two-sided sign test gives *p* = 0.0018 if claims are independent. Claims in a batch shared a verifier. Reviewers identified the condition in all ten blinding checks. The first stage passed its original criteria. The combined procedure remains a pilot with unknown cost and error rate.

**Monitoring gap.** Adjudicators confirmed that two claims rated P3 in batches warranted P2. Both would escalate, leaving the audit pool for singly checked claims. Even if a second checker rated them P2, the initial P3 would stand because the rule only adjudicates disputes about whether the problem exists or crosses the P0/P1 threshold. [Escalation and audit rule](METHODS.md#batched-verification)

## Effort and test-first instructions

**I kept high effort for code fixes.** On the same 53 trip-planning tasks, checks found at least one defect attributable to the fix in **24 patches at high effort and 33 at medium**. Medium used about 18% fewer weighted tokens and 11% less total fixer time. I judged the nine extra affected patches too costly for that saving.

That patch count was a secondary measure. The primary comparison counted failed checks attributable to each fix. High effort had fewer failures on 19 tasks, medium on nine, and 25 tied. Several checks can expose the same defect.

Each row compares an Opus 5.5 setting with high effort and no extra instruction. Better means fewer failed checks on the same task.

| Intervention | Better | Worse | Tied | Two-sided p |
| --- | ---: | ---: | ---: | ---: |
| Medium effort | 9 | 19 | 25 | 0.0872 |
| Add a red/green TDD line | 7 | 14 | 32 | 0.1892 |

The primary comparison favored high effort but missed the preset significance threshold (*p* = 0.0872, threshold 0.05). It also failed to establish that medium kept the quality loss within my tolerance. The decision applies to this coding workflow. I ran each setting once per task in one repository.

**Two limits on the quality comparison.** The scorer caught defects in only seven of 13 known-defective patches from the earlier replay. Its detection rate on the new patches is unknown. On 17 shared tasks, two high-effort runs with the basic prompt, 15 days apart, differed by a similar margin. The later run had fewer failures on seven tasks, the earlier run on four, with six ties. The difference in win rates was 17.6 percentage points, close to the 18.9 points between high and medium across 53 tasks. The dates and loaded context differed, so this smaller comparison cannot measure ordinary run-to-run variation precisely.

All 53 control patches already changed test files. A changed file cannot establish the order of testing and implementation. A separate check of the scorer left the test-first result unresolved.

## Checking the grader

**Test-first experiment.** The scorer had to catch at least ten of 13 known defective patches before I could use a small measured effect to rule out a useful benefit. It caught seven. That left the extra sentence about test-driven development (TDD) unproven.

**Communication preferences.** In a separate pilot, I checked a sample of claims the grader marked as failures. I confirmed 9/20 on the first check and 11/20 after revising the grading instructions. The minimum was 16/20. Version 0.2 stopped on December 12 before the main comparison. This tells me the grader missed its target. The effect of the communication preferences remains unknown. Version 0.3 has a separate protocol and updated measurement checks.

**Decision.** Before comparing two methods, check whether the grader catches known mistakes and whether the mistakes it reports hold up. The first check above tests missed errors. The second tests false alarms.

## Memory and enforcement

**Three memory rules.** Of 32 records, 18 were valid scored attempts. The clean comparisons for two rules had three attempts per arm without a recurrence. The tool-choice comparison retained only one and two attempts, with eligibility influenced by tool choice. The remaining memory stayed in place.

**Two document rules.** A license line and a test-count update were each checked three times per condition. All 12 final outputs passed the specified checks. The test-count check only detected stale numbers. All six updates showed matching counts in both places, but no saved test report established how many tests passed.

Each of the six check-only runs had a rejected first attempt. The six prose runs succeeded on the first recorded commit attempt. The detector was disabled in the prose runs, so earlier drafts cannot be compared.

## Verification brief

**December 10.** The original Haiku workflow passed 228 candidate findings through verification, with 60 sent to refuters. No claim was refuted there. A separate comparison used 85 distinct claims from 13 pull requests.

| Assignment | Rejected / checked |
| --- | ---: |
| Haiku, original brief | 0/85 |
| Qwen, lenient recheck | 1/84 |
| Haiku, strict recheck | 8/85 |
| Sonnet, strict recheck | 7/85 |

Haiku changed 21 of 85 verdicts across four categories. Eight became rejections. Qwen left claim `01-20` unchecked. The strict runs agreed on four rejections, including three examples with the same behavior before and after the change. Of Haiku’s eight rejections, those three and four decisions about intended behavior had supporting evidence. One remained unresolved. Across both strict runs, four of eight distinct decisions about intent had support.

The strict assignment included scope and severity. I wrote the [five-check procedure](METHODS.md#five-check-verifier) after this one test of 85 claims from 13 merged Python pull requests. It did not test the final procedure as a whole, isolate individual checks or establish their best order. I now flag disputed intent for a person to decide.

## Testing the workflow

**Question.** Could I get a lower-cost model to do work of comparable quality to a model I expected to be stronger? I gave Haiku 5.5 [specific roles and checks](METHODS.md#how-i-set-up-haiku). GPT Sol 6.2 Ultra received the same assignments in Codex and chose how to delegate them. Both workflows used multiple agents in all three tests.

| Task | Sol effort | Sol sub-agents |
| --- | --- | ---: |
| [N1 · Code review](#historical-code-review) | Ultra | 29 |
| [N2 · Research](#research-comparison) | Ultra | 3 |
| [N3 · Document extraction](#filing-extraction) | Ultra | 8 |

Each count covers sub-agents used during one run. It gives no measure of peak concurrency or total cost. [Source of the run details](DATA.md#workflow-settings)

**What counts as keeping up?** In N1 I counted known defects found. In N2 I checked both support and coverage, since an answer can be accurate while missing important information. In N3 I counted the weaknesses found and separately checked the details reported about them. The tasks have different scoring rules. An overall win count would hide those distinctions.

**What the design can establish.** These runs show what I got from the complete workflow. Each ran once, with no preset tolerance for calling the results equivalent. There was no separate run of Haiku with the task instructions alone. The full workflow’s contribution and its total cost relative to Sol remain unknown.

**The next test I would run.** Give both Haiku and Sol the same new tasks, each with and without the workflow. Set acceptable error rates and the available time and budget before starting. Repeat the runs and grade the answers blind. Comparing Haiku with itself would show what the workflow added. Comparing the two models under the same instructions would show how much of the difference remained.

## Historical code review

**N1 · Scored December 10.** GPT Sol 6.2 Ultra used 29 sub-agents to review 13 historical Python changes. Each change had one known defect fixed later by a maintainer. Haiku found all 11 that Sol found and one more, for 12 of 13. Both received partial credit on the remaining case. Including partial matches gives Haiku 13 and Sol 12.

**How I divided the search.** For each group of changes, five Haiku readers covered the new logic, its callers, edge cases, state and error handling, and compatibility. Other agents checked groups of claims. Disputed or serious findings went to a fresh reader. A final challenge looked for missed or overstated issues.

**Where the workflow made a visible difference.** Haiku’s red team added the Windows path issue, which Sol also found. Haiku’s unique hit was a different case involving `async for`. The shared partial match identified the right mechanism but used inputs the maintainer’s fix left unchanged. Haiku submitted 237 entries and Sol submitted 89. After grouping duplicates, Qwen counted 92 and 85 distinct issues respectively.

Opus 5.5 reviewers matched entries blind, with adjudication and a separate challenge. Opus shares a model family with Haiku. Later additions to Haiku’s answer repeated a hit it already had. With one run per workflow and only one case separating them, overall performance and cost efficiency remain open. [How to check a claimed defect](METHODS.md#five-check-verifier)

## Research comparison

**N2 · Run December 10.** Both workflows researched which rules applied to an Ontario bookkeeping firm using AI and which had recently changed. The Haiku lead assigned work to 14 agents. GPT Sol 6.2 Ultra used 3 sub-agents. Each workflow delivered one answer. Qwen graded the answers blind and its lead overrode two calls, one in each answer’s favor.

| Measure | Haiku team | Sol in Codex |
| --- | ---: | ---: |
| Fully supported claims | 41/45 | 43/44 |
| Partly supported | 3 | 1 |
| Wrong | 1 | 0 |
| Important findings unique to that answer | 7 | 16 |
| Claims containing multiple facts | 15 of 45 | 20 of 44 |
| Listed changes outside the requested window | 5 of 10 | 0 of 7 (1 undated) |

**How to read the counts.** Qwen found that 35 of 89 numbered claims combined multiple facts, including 20 from Sol. Of Sol’s seven listed changes, six fell within the requested window and one source gave only the year. Qwen also identified one change Sol omitted from its list.

**Where Haiku fell short.** Haiku’s answer covered fewer important points and included five changes outside the window. One wrong and two partly supported claims appeared in edits after the team’s initial checks. Some issues were already present in the draft. The earlier 35-claim draft never received comparable blind grading, so the size of the editing effect is unknown.

**Change to the procedure.** Recheck edited claims in context and keep jointly required conditions together. Ask for the event behind each date. Haiku’s graders treated pages marked “current to” a date as evidence that a rule changed then. [Source-backed research workflow](METHODS.md#source-backed-research)

## Filing extraction

**N3 · Run December 12.** Haiku matched Sol on finding **all 16 material weaknesses** in eight annual reports. The harder part was extracting the right details. Qwen initially marked 159 fields correct for each. After I checked a sample against the reports, Haiku had **155** correct and Sol **164**. Eight points of that difference came from the interpretation of one date.

| Grade | Haiku before | Sol before | Haiku after | Sol after |
| --- | ---: | ---: | ---: | ---: |
| Correct | 159 | 159 | **155** | **164** |
| Partly correct | 6 | 3 | 6 | 2 |
| Wrong | 0 | 0 | 4 | 0 |
| Missed | 3 | 6 | 3 | 2 |

**What the task measured.** Both sides received identical texts of eight Form 10-K annual reports filed from November 18 to December 11, 2026. Each company reported ineffective internal control over financial reporting. The task asked for 11 facts per report and five per material weakness, giving 88 + 80 = 168 fields per answer. Each value required an exact quotation of at most 40 words and a location. If the filing was silent, the answer should say `not stated`.

### Spot check

I checked selected fields in two of the eight reports with the answer labels hidden. I disagreed with **5 of 18 numbered checks**. One check grouped three weaknesses, so the changes affected **7 of 20 field pairs**. Six other reports retain Qwen’s grades throughout.

| Report and field | What changed | Why |
| --- | --- | --- |
| f01 · F3 | Haiku partly → correct | A zero-width space caused the quote matcher to reject an exact quotation. |
| f07 · F8 | Sol partly → correct | The opening sentence repeated actions already listed in the answer. |
| f07 · M5 for four weaknesses | Haiku correct → wrong each time. Sol missed → correct each time. | September 30 was the assessment date. The filing gave no date of first identification. |
| f07 · M1 for weakness 2 | Haiku correct → partly | The board change came after the assessment. The two disclosures could both be true. |

**How much depended on the date rule?** The recorded spot check gave **Haiku 155, Sol 164**. Two alternative readings show how much the totals depend on distinguishing first identification from assessment or disclosure.

- **Restore Qwen’s grades for both answers on the four f07 date fields.** Keeping all other corrections would give **Haiku 159, Sol 160**. Each restored pair adds one correct answer to Haiku and removes one from Sol.
- **Apply my first-identification rule to f08 as well (inferred).** I did not spot-check f08. The filing says the company disclosed three weaknesses in its report for the quarter ended June 30, 2025. If that disclosure does not establish when the company first identified them, Haiku’s three `not stated` answers would count as correct. Sol already said the first-identification date was unstated and gave the reporting quarter. Starting from the recorded spot check, this would give **Haiku 158, Sol 164**.

Both calculations leave the recorded grades unchanged. The 168 fields share documents and assumptions. They are observations from one assignment.

**Why check accepted answers?** In the sample reserved for finding false passes, I checked 11 fields that Qwen had marked correct for both workflows. I downgraded one answer. Across the 147 fields Qwen considered unambiguous, the two initial partial grades fell on different fields. The initial totals were equal at 146 correct each. After the spot check, those totals were 145 for Haiku and 146 for Sol.

**What the quotes tell us.** The corrected matching procedure found all 290 Haiku quotations and all 298 Sol quotations after whitespace and zero-width space normalization. A quotation can occur verbatim and still refer to the wrong event. [Try the same check on an everyday document](METHODS.md#document-extraction)

### Run conditions and limits

- **Haiku 5.5** ran 14 agents at maximum effort for about two hours. The lead rechecked edits. The run log describes a memory file opened and reported unused, a temporary helper file created and removed, and an incomplete initial read that a verifier covered.
- **GPT Sol 6.2 Ultra** used 8 sub-agents in Codex. File timestamps suggest about 20 minutes. The two runs used different plans and Sol’s allowance use was unrecorded. Their costs cannot be compared.
- **Grading changed from the plan.** Instead of two independent Opus readings per filing with adjudication, five Qwen agents divided the filings and a lead consolidated and sampled their work. Qwen initially preferred Haiku for an auditor because Sol missed two remediation answers. That judgment weights the consequences of particular omissions. The table counts fields equally.

One search supplied the eight reports. Each workflow ran once. This comparison leaves the effect of model choice, effort, staffing and individual checks unresolved.

[Recount the fields](DATA.md#filing-grades) · [Field-level grades](data/filing-grades.json) · [What the workflow delivered](README.md#-can-a-cheaper-model-keep-up-with-a-stronger-one)

## Lessons from other projects

I drew these lessons from work outside the main experiment series. The projects used different tasks and scoring rules.

- **Check the explanations too.** Blind checks agreed with 168 of 168 answers in a financial reporting course and 167 of 168 in an audit course. An outside review still led to 40 accepted points in reporting and 62 applied results covering 74 claims in audit. Those counts include corrections to explanations and conditions. Several claims can describe the same issue. The keyed verdicts stayed the same.
- **Give reviewers the supporting material.** In a review of a benchmark report, six apparent discrepancies on the front page had support elsewhere in the project. I would give a reviewer the relevant source tables and decision rules alongside the summary, then ask which statements a reader could verify from the summary alone.
- **Qualify the grader on separate examples.** In ICFR Agent Evals, the first grader failed its calibration check. The second passed under the replacement procedure set before grading. The later evaluation used a separate reliability check.
- **Reserve cases before fixing the checker.** In AI Reel Generator, fixes that caught missed claims also flagged ordinary lines. In round six I introduced two sets the fixer had never seen and limited the work to three passes. That experience motivates setting the stopping rule earlier. It cannot tell me how many rounds an earlier rule would have saved.

[Source records and limits](DATA.md#additional-project-records)
