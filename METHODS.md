# 🧰 Working methods

[README](README.md) · [My techniques](PRACTICES.md) · **Methods** · [Initial findings](INITIAL.md) · [Experiments](RESULTS.md) · [37 techniques](CATALOGUE.md) · [375 entries](EVIDENCE.md) · [Data & checks](DATA.md)

The procedures below reconstruct my workflows from the study records. The reusable briefs are condensed adaptations. Where a later result suggested an extra safeguard, I label it separately. The recorded team sizes describe a particular run. A single reviewer can also follow the checks in sequence, although that loses the independence of a separate reader.

## How I set up Haiku

I used Haiku 5.5 for the lead and every agent preparing the answers. I specified who would find, check and challenge each result. GPT Sol 6.2 Ultra organized its own work on the same tasks, using 29 sub-agents for code review, 3 for research and 8 for document extraction. Separate graders scored the finished answers with the model names hidden.

1. **Split the work by what someone might miss.** In code review I assigned five types of defect to separate readers. For research I split the question by subject. For extraction I gave each reader one report.
2. **Give a second reader something concrete to check.** Ask for the input that produces a failure, the passage that supports a claim or the sentence that dates an event. Keep uncertainty attached to the answer.
3. **Ask a fresh reader to find omissions and overstatements.** In the code review, this step caught a Windows path issue that earlier stages missed.
4. **Recheck the final wording.** I added this step after N2. One wrong and two partly supported claims appeared in edits after the initial checks. In N3 the lead rechecked edits, but a mistaken assumption about a date still survived.

[What happened on each task](README.md#-can-a-cheaper-model-keep-up-with-a-stronger-one) · [Study design and limits](RESULTS.md#testing-the-workflow)

### Try it in three chats

Here’s a smaller version for a task such as comparing two quotes for a home repair. Use the same model in all three chats. Give each chat the original quotes. This is a suggested adaptation of the workflow.

**1. Find the facts.** Give the first chat the question and the documents.

> Compare the two quotes. List the total price, work included, exclusions and completion date for each. Quote the supporting line for each answer. Write “not stated” where a detail is missing.

**2. Look for omissions.** Give a fresh chat the same question and documents. Keep the first answer out of this chat so the second reader can form its own view.

> What could change which quote I choose? Check for excluded work, extra charges and dates that are estimates. Give the exact wording for each point.

**3. Resolve differences.** Give the last chat the question, documents and both answers.

> Check each disagreement against the original quotes. Keep a list of unanswered questions. Show me any claim you changed and the line that justifies the change.

Read the original lines that could change your choice. Compare the final answer with the first one. Count the omissions the extra steps fixed, the mistakes they introduced and the extra time you spent.

## Whole-repository review

**Input** — One fixed snapshot, a task description and the same review scope for every independent read. Keep earlier reviews and the author’s reasoning out of the review copies.

| Role | What I ask for | Handoff |
| --- | --- | --- |
| Finder | Examine one assigned area. Name a failure, its location, the triggering input and the expected and actual outcomes. | One record per candidate finding |
| Verifier | Reproduce or challenge each claim. Report how far the evidence reaches. | A verdict and evidence per finding |
| Synthesis | Merge duplicate descriptions of the same problem. Preserve distinct failures and unresolved disagreements. | A list of verified problems grouped by severity |
| Outside reader | Start from the same snapshot and scope in isolation. | A separate list to match against the first one |
| Red team, where used | Challenge the proposed conclusions and look for missed cases. | Specific objections and the changes they caused |

**The specialist review** paired six agents focused on specific parts of a trip planner, such as parking and vehicle data, with four agents reviewing broader concerns, such as architecture and documentation. Each assignment had its own verifier. I grouped reports of the same issue and counted which issues the specialists found, which the general reviewers found and which both found. [What the specialists added](RESULTS.md#review-coverage)

**The six-job comparison** used seven specialist finders, three verifiers and one synthesis. Opus 5.5 ran at high effort for finding and checking, maximum for synthesis. Two separate Codex threads received isolated copies. The independent reads could run in parallel. The lead compared their outputs only after each finished. One internal round was the stopping point.

**The five-finder workflow** used five finders, two verifiers, a first synthesis, a red team and a final synthesis. The sizing experiment compared the results through verification. It left all five areas in place when reducing the number of finders to two.

**Decision rule.** Count verified problems unique to each read at the same severity threshold. Ten reports describing one root cause count once. If the narrower review drops a whole topic, record that change separately from staffing. [Measured trade-offs](RESULTS.md#review-coverage)

## Five-check verifier

**Why I check the earlier version.** A failure can reproduce exactly as reported and still predate the patch. In [one experiment on 13 merged Python pull requests](RESULTS.md#verification-brief), Haiku and Sonnet rechecked the same 85 claims under a stricter brief. Both identified three examples where the earlier code behaved the same way.

**What I adopted.** I combined the checks below after that experiment. Haiku and Sonnet belong to the same model family, and each used several agents. The experiment changed several instructions together. It did not test this five-step procedure as a whole, establish the best order or validate it with Opus on my repositories.

| Order | Check | Required output |
| ---: | --- | --- |
| 1 | Reproduce | Exact input, expected output, observed output and relevant location |
| 2 | Compare the baseline | Result from the same input on the earlier version under matching conditions |
| 3 | Check intent | Requirement or changed test that clarifies the expected behavior, with an exact reference |
| 4 | Narrow the scope | Inputs actually demonstrated, exceptions and any unsupported part of the claim |
| 5 | Rate severity | Impact, confidence, strongest reason to rate lower and remaining uncertainty |

**Brief for one claim**

> Check this finding independently. Run the reported case on the reviewed version. For a proposed change, run the same case on the earlier version under matching conditions. Record both outputs. If they are identical, say what this input rules out and whether the underlying issue still needs attention. For intent, first look for a test the change added or edited, then check the requirements and documentation. Quote the relevant line if the behavior may be deliberate. Limit the claim to what you demonstrated. Assign severity last and explain what could lower it.

**Routing**

- Same failure before and after → classify that example as pre-existing. Keep it in a whole-project issue list if relevant. A different input might still reveal a new failure.
- Whole-repository review → record that there is no baseline. If a change has a baseline you could not run, leave attribution open and request a targeted check.
- Evidence of intent → quote the evidence and send it for a decision. The strict trial counted behavior judged intentional as grounds for rejection. The working procedure preserves those claims for review.
- A partly supported claim → retain the narrower supported statement. Record what remains unknown.
- A second opinion → give the next reviewer a different question, such as checking intent or finding a counterexample, without showing the first verdict.

**Output record**

```text
ID | location | claim | input | expected | original | revised
intent evidence | demonstrated scope | verdict | severity | confidence
reason to rate lower | unresolved question | action
```

[What changed when the brief changed](RESULTS.md#verification-brief)

## One revision

1. Save the original output. Give the independent reviewer the issue, earlier version and proposed change. Withhold the author’s transcript.
2. Ask for a reproducible example. In the November trial, the reviser saw the unverified notes. My recommended procedure checks each example first.
3. Make one revision. List each finding acted on and explain decisions to decline or defer the others.
4. Rerun the original reported failure and the reviewer’s examples. Add neighboring inputs that previously worked. Compare the versions with the same expected result.
5. For consequential changes, commission a fresh read of the revision. Open a separate finding for each demonstrated regression. Stop the scheduled round here. Another unstructured approval is a weak exit condition.

### Worked case from the replay

A parking rule gave the first six hours free and charged three dollars per hour thereafter. One generated patch passed the selected tests but charged **$24 for eight hours**. The pre-change code and the historical fix charged **$6**.

| Duration | Expected charge | Reason to check |
| --- | ---: | --- |
| 5 hours | $0 | Below the threshold |
| 6 hours | $0 | Exact threshold |
| 7 hours | $3 | First billable hour |
| 8 hours | $6 | Recorded failure |

Only the eight-hour comparison is quoted from the experiment. The other three are proposed regression checks derived from the rule. Keep the pricing assumption fixed when comparing versions.

[Original replay](INITIAL.md#outside-review) · [30-patch follow-up](RESULTS.md#revision-quality)

## Batched verification

**December 11 amendment adopted.** I started a monitored pilot on November 20 for checking Codex and other OpenAI review findings on my own repositories. The amended rule calls for the [five checks](#five-check-verifier) and gives second reviewers a different question. Reviews from other sources still get a verifier and an independent challenger on every claim.

**What I tested on December 2.** The [80-claim comparison](RESULTS.md#batched-claims) measured first-pass batching with the earlier brief. The cost projection assumed a separate second checker for each escalated claim. The experiment did not measure the December 11 combination of five checks, targeted second passes in batches and a revised audit.

### Procedure at the reviewed commit

**First pass.** Group four to six claims by file or subsystem. Merge small groups with the nearest related area. If the entire review has fewer than four claims, use one verifier per claim. Each verifier works offline from a read-only snapshot of the reviewed version, uses synthetic examples and reports all five checks for each claim independently, in the original order.

**Second pass.** Send a finding flagged as potentially intentional directly to a person with the quoted evidence. Otherwise, use the table below. Withhold the first verdict. Group claims by question, then by area, in batches of four to six. Send fewer than four together to one checker.

| Reason to escalate | Question for the second checker |
| --- | --- |
| Confidence below high or an earlier version that could not be run | Can you settle the specific doubt about the baseline or intent? |
| P0 or P1 at release, the two highest priorities | What is the strongest reason to rate this lower, and does the code support it? |
| Rejected finding | Can you find and run an input that demonstrates the reported failure? |
| Missing runtime evidence | Can you design or run the missing test on a scratch copy? |

**Decision.** An adjudicator resolves disagreements about whether the defect exists or whether it meets the P0/P1 threshold. Otherwise the first rating stands. A P3 rating can therefore survive a second checker’s P2 assessment. Escalation also removes that claim from the single-check audit pool. [Two examples](RESULTS.md#batched-claims)

**Audit.** Use the review date as the random seed. Sample five claims that received only one check, plus up to five high-confidence downgrades from P0/P1. Give each sampled claim to a fresh verifier at the same effort, one claim per agent, with the original verdict hidden. An adjudicator resolves disagreements. The audit no longer adds a second challenger.

- If the audit finds a real P0/P1 issue that the verifier rejected or rated below P1, stop the pilot and restore full checking for this review and future reviews. The amended rule leaves the exact fallback procedure open.
- If a P3 or lower rating should have been P2, log the error and continue the pilot.

**Audit limits.** The log contained no completed audit at the reviewed commit. About 60 audited claims without a missed P0/P1 is an operational checkpoint. Random and targeted samples can overlap, and claims can share a batch or verifier. The pooled count cannot establish a miss rate below 5%.

**Additional safeguards I recommend.** Log both ratings and the reason for each escalation. Adjudicate P2/P3 disagreements if the rating determines whether a fix proceeds. Audit some escalated claims as well. Keep random and targeted counts separate and flag overlaps. Define the fallback before using the pilot. [Results and limitations](RESULTS.md#batched-claims)

## Source-backed research

**Actual run.** My December comparison used 14 Haiku 5.5 agents at maximum effort under a lead. The task required a date-bounded answer, five coverage areas, primary evidence, numbered claims and a separate list of gaps.

| Stage | Agents | Recorded result |
| --- | ---: | --- |
| Check source access | 1 | Confirmed the search route worked |
| Scope | 1 | 25 subquestions in five areas |
| Collect | 5 | Six claims per area, 30 total. Another 24 items remained unconfirmed. |
| Grade | 5 | Checked the 30 claims against their sources |
| Challenge | 1 | Raised 30 points and contributed five more claims |
| Synthesize | 1 | Drafted 35 claims. Follow-up edits brought the final count to 45. |

**Brief for the research lead**

> Define the decision, audience, jurisdiction, time window and exclusions. Separate the questions that must be answered from optional context. For each claim, provide the source, exact supporting passage or section, source date and confidence. Identify conflicting evidence and missing coverage. Attach every reported change to the event that occurred and the date it occurred. Link the summary to the claim IDs.

**Claim record**

```text
ID | claim | source URL | section or passage | publication date
event date | conditions | confidence | counterevidence | status
version checked | final wording checked | unresolved gap
```

**Correction after the comparison.** Recheck changed claims and any summary that depends on them. A document’s update date alone cannot establish when a rule changed. Keep jointly required conditions together. For example, if a policy requires approval and a signed form, a shorter sentence saying that approval suffices changes the requirement.

[Where the research workflow missed important information](RESULTS.md#research-comparison) · [Citation evidence](INITIAL.md#citation-guidance)

## Document extraction

**Try this with a receipt, an email or a report.** List the facts you need. Then give the document and this instruction to the assistant.

> For each fact I asked for, give the answer, the exact words that support it and where they appear. For every date, say what happened on that date. If the document doesn’t say, write “not stated”. Keep related facts in separate rows.

Suppose the only message says “Order shipped on 6 May. Delivery expected by 9 May.”

| Question | Answer | Supporting words |
| --- | --- | --- |
| When did it ship? | 6 May | “shipped on 6 May” |
| When was delivery expected? | By 9 May | “Delivery expected by 9 May” |
| When did it arrive? | **Not stated** | The message gives an estimate only. |

**Check the answer in two steps.** Find the quoted text in the original. Then read it with the question beside it. If a date appears in several answers, check each one that relies on it. Sample some answers the reviewer accepted as well.

**What I ran in N3.** Eight Haiku agents took one annual report each. Four others verified the answers, one challenged the findings and one combined them. The lead rechecked edited values, applying the lesson from N2. The quote check ultimately matched every quotation, yet one assessment date still appeared as four unsupported identification dates. The shipping example and prompt above are adaptations. Their effect hasn’t been measured.

[N3 scores and checks](RESULTS.md#filing-extraction) · [Mark missing information](evidence/S2.md) · [Choose what to check](evidence/V7.md)

## Numerical analysis

**Adaptation from external research.** My experiments did not measure a general improvement on spreadsheets. The procedure below adapts the [executable-rule finding](INITIAL.md#executable-rules).

1. Write the relationship that should hold. Specify units, period, sign, rounding and tolerance.
2. Map each input to a field or source cell. Mark missing inputs explicitly.
3. Recompute independently in a spreadsheet or a small program. Preserve the observed value, computed value and difference.
4. Test the rule once with matching numbers and once with a deliberate mismatch. Require an exception on the mismatch.
5. Ask the model to explain residual exceptions from the supplied evidence. Leave unresolved differences visible.

Example for a quantity reconciliation with zero tolerance. Starting stock 120, receipts 35 and shipments 18 imply closing stock 137. A reported 135 leaves a difference of −2. A plausible story about the missing units still needs a source.

## Writing and synthesis

**Adaptation from the research run and published work.** Compare each changed statement with its source for population, date, denominator, conditions and causal language. When an editor divides one claim into two, check that both still carry the necessary qualifications.

In a [study of abstract summaries, Table 2](https://doi.org/10.1098/rsos.241776), an accuracy instruction changed the number of summaries containing generalized conclusions out of 100 from 65 to 80 for ChatGPT-4o and 31 to 24 for Claude 3.5 Sonnet. The researchers classified the language of the summaries. The instruction alone gave no consistent protection.

**For a learner.** Practise with an assisted example, then assess the next attempt without assistance. A [randomized study of cover letters, Study 2](https://arxiv.org/pdf/2502.02880) found better subsequent unaided writing ratings after assisted practice. Transfer to other kinds of writing remains an open question.

[Return to the overview](README.md)
