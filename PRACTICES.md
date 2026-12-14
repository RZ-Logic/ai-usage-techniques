# 🔬 Techniques from my experiments

[README](README.md) · **My techniques** · [Methods](METHODS.md) · [Initial findings](INITIAL.md) · [Experiments](RESULTS.md) · [37 techniques](CATALOGUE.md) · [375 entries](EVIDENCE.md) · [Data & checks](DATA.md)

<!-- github-navigation -->
[**Search and filter all 19 techniques ↗**](https://rz-logic.github.io/ai-usage-techniques/#practices) · Choose an area or finding in the interactive guide, or expand a result below.
<!-- /github-navigation -->

These 19 entries cover decisions I made, comparisons I ran and mistakes that changed how I work. Several draw on the same experiment. They overlap with the [37 topics in my research plan](CATALOGUE.md). The [375 external evidence entries](EVIDENCE.md) are counted separately.

[Review coverage](#review-coverage) · [Checking a result](#checking-a-result) · [Research and documents](#research-and-documents) · [Models and effort](#models-and-effort) · [Testing the checks](#testing-the-checks) · [What I would stop doing](#what-i-would-stop-doing)

**How to read the labels.** “Observed benefit” means the technique helped in the setup I tested. “Quality trade-off” means the cheaper setting also produced more errors in this run. “Keep current setup” is my recommendation when the comparison leaves quality uncertain. “Met criterion” means the result cleared a threshold I set in advance. A pilot tests feasibility. A case study shows a workflow in use. A lesson explains what I would change after a mistake.

## Review coverage

### Keep an independent Codex review

<details open>
<summary><strong>Observed benefit</strong> · One extra read added an estimated 28.67 findings per job.</summary>

**What I found.** I compared one full Claude review round with independent Codex reads of the same six repository snapshots. One Codex read added an estimated 28.67 medium-or-higher defect groups per job. The 90% interval was 13.73 to 43.61.

**How to apply it.** Give each reviewer the same version and scope. Keep their findings separate until both finish. Merge duplicates and count confirmed problems only the second reader found.

**Limit.** The scoring procedure changed after the pilot. Of 172 estimated additions, 43 depend on sampling. The result for high severity alone was inconclusive.

[Six-job comparison](RESULTS.md#paired-reviews) · [Review setup](METHODS.md#whole-repository-review)

Related research topics · [V3](evidence/V3.md) · [V2](evidence/V2.md)

</details>

### Use specialist agents alongside general reviewers

<details>
<summary><strong>Observed benefit</strong> · Six specialist reviews found 38 confirmed issues the four general reviews missed, including one critical and ten high-severity issues.</summary>

**What I found.** In one repository review, the specialists and their verifiers found 48 of 55 confirmed issues rated medium or higher. The general reviewers and their verifiers found 17. They shared ten findings, and the general reviews contributed seven unique issues.

**How to apply it.** Give each specialist a specific area to investigate, such as pricing or data integrity. Have general reviewers check the whole project independently. Verify each finding, merge duplicates and count what each group added.

**Limit.** I compared ten assignments within one recorded review. I did not rerun it with four agents covering all ten areas, so I cannot separate the effect of specialization from team size.

[Coverage analysis](RESULTS.md#review-coverage) · [Role assignments](METHODS.md#whole-repository-review)

Related research topics · [O1](evidence/O1.md)

</details>

### Size the team with coverage held fixed

<details>
<summary><strong>Observed benefit</strong> · Five finders caught more serious problems in both runs.</summary>

**What I found.** I kept the same five subject areas and two verifiers. Five finders produced eight and seven high-or-higher groups. Two finders produced six in each run.

**How to apply it.** I would keep five finders for this workflow. When comparing team sizes, track serious findings and total work through verification and synthesis.

**Limit.** One rating change could reverse the decision. The projected 5–8% saving from downsizing applies to a larger workflow, and the first run had slightly different inputs.

[Staffing comparison](RESULTS.md#review-coverage) · [Five-finder setup](METHODS.md#whole-repository-review)

Related research topics · [O1](evidence/O1.md)

</details>

### Repeat a review to measure what one pass misses

<details>
<summary><strong>Observed benefit</strong> · The second run found three to six extra problems.</summary>

**What I found.** On one snapshot, repeating the five-finder review raised the combined count from 23 to 29 medium-or-higher groups. Repeating the two-finder review raised it from 24 to 27.

**How to apply it.** Repeat an important review in a fresh session before sharing any earlier findings. Record which additional findings survive verification.

**Limit.** The four runs together found 36 groups. Each run found 61–67% of that observed set. No one knows how many all four missed.

[Repeat runs](RESULTS.md#review-coverage)

Related research topics · [V6](evidence/V6.md) · [V2](evidence/V2.md)

</details>

### Compare reviewers on the same work

<details>
<summary><strong>Met criterion</strong> · Codex led on 10 patches and Opus on two under the original rule.</summary>

**What I found.** On 30 patches, each reviewer had two-thirds of its claims verified. Codex Max reported twice as many claims as Opus 5.5 Max. Eighteen patches tied.

**How to apply it.** Compare the same drafts or patches with the same instructions. Count distinct verified issues per task and the false alarms someone must resolve.

**Limit.** Each reviewed once. Codex had seen the patches twice. Claude agents wrote the patches and checked the claims. I made nine comparisons without adjusting for multiple tests. Two post hoc checks gave 9–2 after dropping a disputed claim and 4–4 when I required execution on the exact input.

[Primary and alternative scoring](RESULTS.md#reviewer-comparison) · [Earlier 17-patch replay](INITIAL.md#outside-review)

Related research topics · [V3](evidence/V3.md) · [V2](evidence/V2.md) · [M1](evidence/M1.md)

</details>

### Add a red-team critic after a strong review

<details>
<summary><strong>Keep current setup</strong> · A red-team critic led a plain check on four patches to one, short of my threshold.</summary>

**What I found.** After a strong Opus 5.5 review of 30 patches, red-team critics added 15 new verified defect groups and plain checks of the same review added 11, each over two runs. For one run per package (post hoc) the counts were 10 to 11 against five to seven. Neither critic disputed any of the review’s own problems.

**How to apply it.** After a strong review, give one extra critic the same material and the review, and ask it to argue against the review. Check every point before acting on it. Count the new confirmed problems and the points that fail.

**Limit.** The sign test gave *p* = 0.375. The smallest split that could have passed was 6 to 0, with every alternative count agreeing. The red team made 2.4 times as many claims, and 59% of them failed outright, against 34% for the plain check. Its critics cost about 20% more, and about 72% more including the checks (estimated). I tested read-only critics on code review in one repository, with Claude in every role.

[Red-team comparison](RESULTS.md#red-team-after-a-strong-review) · [Reviewer bench](RESULTS.md#reviewer-comparison)

Related research topics · [V4](evidence/V4.md)

</details>

## Checking a result

### Compare the original behavior and check intent

<details>
<summary><strong>Observed benefit</strong> · Haiku rejected eight of 85 claims under a stricter brief, up from zero.</summary>

**What I found.** Across all verdict categories, 21 of 85 judgments changed. Of the eight new rejections, three involved examples that behaved the same before the change. Later evidence supported four decisions about intent. One rejection remained open.

**How to apply it.** Run the same example on both versions. Check the requirement and any changed tests. If intent is unclear, surface the disagreement for a decision.

**Limit.** This was one test of 85 claims from 13 merged Python pull requests. I changed several instructions together. I wrote the five-check procedure afterward and have not tested it as a whole.

[Verification comparison](RESULTS.md#verification-brief) · [Five-check procedure](METHODS.md#five-check-verifier)

Related research topics · [V2](evidence/V2.md) · [H4](evidence/H4.md)

</details>

### Check what a revision broke

<details>
<summary><strong>Lesson</strong> · Eight of nine revisions with new defects also repaired something.</summary>

**What I found.** A separate check found that all 34 groups named by the original Codex review were gone. In the blind comparison, nine tasks gained a new defect. Four of those ended worse overall.

**How to apply it.** Keep both versions. Test the original failure, nearby inputs that previously worked and a case the reviewer never supplied. Record repairs and new failures separately.

**Limit.** Codex supplied the review notes and was one of three blind readers. Across 30 tasks, 12 improved, four worsened and 14 tied. Using the first checker alone gave 11 improvements and four regressions. Neither result settled the net benefit. The separate check of 34 groups was unblinded.

[Revision results](RESULTS.md#revision-quality) · [Worked example](METHODS.md#worked-case-from-the-replay) · [Earlier replay](INITIAL.md#outside-review)

Related research topics · [V1](evidence/V1.md) · [H4](evidence/H4.md)

</details>

### Give the second checker a distinct question

<details>
<summary><strong>Lesson</strong> · Two readers agreed on existence 80 times and differed on severity 32 times.</summary>

**What I found.** In one review the challenger consumed 43% of weighted tokens. It rated 31 findings lower and one higher. The two readers agreed on whether every finding existed.

**How to apply it.** Share the same requirements and source material. Keep the first verdict hidden. Give the challenger a specific decision to test, such as whether the harm justifies the priority or whether a requirement explains the behavior.

**Limit.** These runs describe what the second reader contributed. A separate benchmark review showed why access to supporting material matters. Neither comparison isolated the wording of the brief.

[Second-check findings](RESULTS.md#batched-claims) · [Reviewer context](RESULTS.md#lessons-from-other-projects) · [Routing](METHODS.md#five-check-verifier)

Related research topics · [S7](evidence/S7.md) · [V4](evidence/V4.md)

</details>

### Batch related claims and audit the downgrades

<details>
<summary><strong>Pilot</strong> · The first verification step used 54.44% fewer weighted tokens.</summary>

**What I found.** On 80 claims, 16 batched verifiers used 45.56% of the individual verifiers’ weighted tokens. They rated 13 claims lower and one higher.

**How to apply it.** For Codex reviews, group four to six related claims and check each separately. Give second reviewers a specific question, group their claims by question and area, and audit a sample of findings that received only one check.

**Limit.** I measured the first pass under the earlier brief. Projected usage of 73–80% assumed one second checker per escalated claim, before adjudication and audit. Those checks never ran. The December 11 pilot combines five checks with batched second passes. Its total cost and accuracy remain unknown.

[Usage and severity](RESULTS.md#batched-claims) · [Pilot procedure](METHODS.md#batched-verification)

Related research topics · [O1](evidence/O1.md) · [V7](evidence/V7.md)

</details>

## Research and documents

### Spot-check answers that passed

<details>
<summary><strong>Lesson</strong> · In a sample of 11 fields the grader accepted for both workflows, I downgraded one answer.</summary>

**What I found.** In eight annual reports, the grader initially gave each workflow 159 correct fields. My wider spot check changed seven field pairs. The final totals were 155 for Haiku and 164 for Sol.

**How to apply it.** Reserve part of the review for answers already marked correct. Hide the author, reopen the source and record any changed judgment alongside the original.

**Limit.** I sampled two reports. The one false pass was only part of the score change. One interpretation of a date accounted for eight points of the nine-point gap.

[Spot-check decisions](RESULTS.md#spot-check) · [How to reproduce the count](DATA.md#filing-grades)

Related research topics · [V7](evidence/V7.md) · [V5](evidence/V5.md)

</details>

### Match each date to the event it describes

<details>
<summary><strong>Lesson</strong> · Every quote matched, yet one date led me to change both answers’ grades on four fields.</summary>

**What I found.** In the research task (N2), a page’s “current to” date was read as the date of a change. In the filing extraction task (N3), I judged that the assessment date in one report could not establish when four weaknesses were first identified.

**How to apply it.** Name the event before extracting its date. Check the verb and subject in the source. When the event is absent, keep its date unknown. Trace repeated dates to their first use.

**Limit.** The recorded scores were 155 for Haiku and 164 for Sol. Restoring the original date grades in one report would give 159 and 160. Separately, extending my rule to three fields in another report would give 158 and 164. That second case is an inference about fields I did not regrade.

[Research dates](RESULTS.md#research-comparison) · [Filing grades](RESULTS.md#spot-check) · [Document procedure](METHODS.md#document-extraction)

Related research topics · [S2](evidence/S2.md) · [V7](evidence/V7.md)

</details>

### Recheck the final wording after edits

<details>
<summary><strong>Lesson</strong> · Three claims in the final edits had errors or incomplete support.</summary>

**What I found.** In N2 one wrong and two partly supported claims appeared in edits after the first checks. I added a final review of changed fields in N3. The repeated date error still survived.

**How to apply it.** Keep the checked draft. Compare it with the delivered version. Reopen the source for every changed claim and review any conclusion that depends on it.

**Limit.** The earlier draft never received comparable blind scoring. I cannot quantify the effect of editing or of the extra check.

[N2 comparison](RESULTS.md#research-comparison) · [Claim record](METHODS.md#source-backed-research)

Related research topics · [O3](evidence/O3.md) · [C1](evidence/C1.md) · [S7](evidence/S7.md)

</details>

### Challenge the draft for missing findings

<details>
<summary><strong>Case study</strong> · A fresh challenger recovered a defect the earlier stages missed.</summary>

**What I found.** In the code review (N1), the Haiku red team found an issue involving a Windows path. Sol also found it. Haiku’s additional hit relative to Sol involved a different case.

**How to apply it.** Give the challenger the original assignment and the draft. Ask which required areas have no evidence. Verify each proposed addition and check whether another finding already covers it.

**Limit.** One recovered issue demonstrates a contribution in this run. I did not compare repeated runs with and without a challenger.

[N1 findings](RESULTS.md#historical-code-review) · [How the stages fit together](METHODS.md#how-i-set-up-haiku)

Related research topics · [V4](evidence/V4.md) · [V2](evidence/V2.md)

</details>

## Models and effort

### Give a cheaper model a structured workflow

<details>
<summary><strong>Case study</strong> · Haiku found 12 of 13 known defects. Sol led on research and filing details.</summary>

**What I found.** I assigned Haiku separate roles for finding, checking, challenging and combining answers. Sol organized its own teams. Haiku found 12 known defects to Sol’s 11. In research, 41/45 Haiku claims and 43/44 Sol claims had full support. In filing extraction, the final counts were 155/168 and 164/168.

**How to apply it.** Choose what quality means for the task. Split by source or failure mode, assign independent checks, and grade the final output with names hidden. Track total time and cost as well as quality.

**Limit.** Both workflows used multiple agents. Each ran once per task. I never ran Haiku without this setup or isolated a model change in one role. Total costs were unavailable.

[Workflow comparison](RESULTS.md#testing-the-workflow) · [Haiku setup](METHODS.md#how-i-set-up-haiku) · [N1](RESULTS.md#historical-code-review) · [N2](RESULTS.md#research-comparison) · [N3](RESULTS.md#filing-extraction)

Related research topics · [M1](evidence/M1.md) · [C6](evidence/C6.md) · [O1](evidence/O1.md)

</details>

### Keep high effort for code fixes

<details>
<summary><strong>Quality trade-off</strong> · The checks flagged 24 of 53 patches at high effort. Medium used 18% fewer weighted tokens but had 33 flagged patches.</summary>

**What I found.** I kept high effort because the savings at medium came with nine more patches showing a defect attributable to the fix. On the primary measure, high effort had fewer failed checks on 19 tasks, medium on nine, and 25 tied.

**How to apply it.** Run both settings on the same fixes. Count how many patches introduce errors and how much work they take to repair. Decide whether the token savings justify the extra failures.

**Limit.** The patch count was secondary. The primary result favored high effort but missed my threshold (p = 0.0872). The scorer detected defects in only seven of 13 known-defective patches. Two high-effort runs 15 days apart showed a similar gap on 17 shared tasks.

[Fixer effort](RESULTS.md#effort-and-test-first-instructions) · [Reviewer settings](RESULTS.md#reviewer-comparison)

Related research topics · [M2](evidence/M2.md)

</details>

## Testing the checks

### Test the grader before trusting a comparison

<details>
<summary><strong>Lesson</strong> · One scorer caught seven of 13 known failures. Another flagged too many.</summary>

**What I found.** The test-first scorer needed ten catches. It found seven. In the v0.2 communication pilot I confirmed only 11 of 20 claims the revised grader marked as failures, below the required 16.

**How to apply it.** Test known mistakes the grader must catch. Then sample its reported failures and check how many are genuine. Set both thresholds before looking at the comparison.

**Limit.** These checks reveal measurement problems. Neither result settles whether the tested instruction improved the answers.

[Grader checks](RESULTS.md#checking-the-grader) · [Test-first comparison](RESULTS.md#effort-and-test-first-instructions)

Related research topics · [V1](evidence/V1.md) · [H4](evidence/H4.md) · [V8](evidence/V8.md)

</details>

### Reserve unseen cases and decide when to stop

<details>
<summary><strong>Lesson</strong> · Fixes that caught missed claims also flagged ordinary lines.</summary>

**What I found.** In a separate project, AI Reel Generator, I introduced two unseen sets in the sixth repair round and limited that round to three passes.

**How to apply it.** Choose a development set and a separate final check before the first repair. Set a stopping rule. If the final cases guide your fixes, reserve fresh cases for the next evaluation.

**Limit.** This is a lesson from another project. I did not measure how many rounds an earlier stopping rule would have saved.

[Project record](RESULTS.md#lessons-from-other-projects) · [Scope of the evidence](DATA.md#additional-project-records)

Related research topics · [V1](evidence/V1.md) · [H4](evidence/H4.md) · [M3](evidence/M3.md)

</details>

### Keep essential rules visible and verify the output

<details>
<summary><strong>Keep current setup</strong> · All 12 final documents passed their checks. Draft quality was harder to compare.</summary>

**What I found.** The mechanical check rejected the first attempt in all six check-only runs. It was disabled for the prose runs. In the separate memory study, only two rules had three clean attempts per condition.

**How to apply it.** Keep important requirements where the assistant will see them. Check the final document against an independent record. For a test count, compare with the actual test report.

**Limit.** I could verify that stale counts were replaced, but the saved evidence did not establish the true count. The small memory study cannot establish that the rules are dispensable.

[Document and memory tests](RESULTS.md#memory-and-enforcement)

Related research topics · [C4](evidence/C4.md) · [C8](evidence/C8.md)

</details>

## What I would stop doing

- **Cutting review areas to save time.** I would keep all areas assigned and test a smaller team on the same scope. [Coverage test](RESULTS.md#review-coverage)

- **Accepting a reproduction as proof that a change caused a bug.** Run the original too. [What the stricter review caught](RESULTS.md#verification-brief)

- **Asking for a second approval without a new check.** The short reviewer approved 17 of 17 patches and found no defects. A revision without notes changed none. [Original replay](INITIAL.md#empty-second-passes)

- **Treating a matching quote as proof of meaning.** Check which event the quoted words describe and which details remain unknown. [Date example](RESULTS.md#spot-check)

**Still open.** I kept high effort for fixes. I would repeat the comparison on other projects to see how often the quality gap recurs. I would also keep testing a test-first instruction, removing memory rules and replacing written instructions with automatic checks.

[All experiment results](RESULTS.md) · [Methods and examples](METHODS.md) · [Return to the README](README.md)
