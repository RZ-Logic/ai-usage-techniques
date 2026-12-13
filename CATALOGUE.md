# 🧭 What do you need help with?

[README](README.md) · [My techniques](PRACTICES.md) · [Methods](METHODS.md) · [Initial findings](INITIAL.md) · [Experiments](RESULTS.md) · **37 techniques** · [375 entries](EVIDENCE.md) · [Data & checks](DATA.md)

<!-- github-navigation -->
[**Search all 37 techniques ↗**](https://rz-logic.github.io/ai-usage-techniques/#catalogue) · Filter by task and copy examples in the interactive guide.
<!-- /github-navigation -->

These are the 37 topics in my original research plan. Pick one problem and adapt the example to your task. Entry counts refer to external research. Links to [my techniques](PRACTICES.md) show what I tried or learned on related tasks.

Select a problem to expand its example, checks and evidence links.

[Five to try first](#five-to-try-first) · [Plan a task](#plan-a-task) · [Check an answer](#check-an-answer) · [Fix recurring problems](#fix-recurring-problems) · [Compare approaches](#compare-approaches) · [Use multiple chats](#use-multiple-chats) · [Tools and code](#tools-and-code)

## Five to try first

These work in a regular chat. Use one on a task you’re already doing.

<details open>
<summary><strong>It makes up missing details</strong> · S2 · 8 entries</summary>

**What to try**

Paste the notes or document. “Use only this text. Quote the words that support each answer. For each date, tell me what happened that day. If a detail is missing, write ‘not stated’.”

**What to check**

“Shipped on 6 May” tells you when the package left. The delivery date is still unknown.

[S2 · 8 entries](evidence/S2.md) · [My work](PRACTICES.md#match-each-date-to-the-event-it-describes)

</details>

<details>
<summary><strong>The answer is too vague</strong> · S1 · 40 entries</summary>

**What to try**

Tell it what you need to do with the answer. “Turn these meeting notes into a task list. For each task, show who’s responsible and when it’s due. Mark anything we didn’t agree on.”

**What to check**

Pick one task and match the owner and date to the notes.

[S1 · 40 entries](evidence/S1.md)

</details>

<details>
<summary><strong>The email sounds nothing like me</strong> · S6 · 2 entries</summary>

**What to try**

Paste a short example of your writing above your draft. “Match the tone and sentence length of my example. Keep the facts in my draft. Don’t copy names or promises from the example.”

**What to check**

Read it aloud. Check that the rewrite hasn’t added a commitment.

[S6 · 2 entries](evidence/S6.md)

</details>

<details>
<summary><strong>It keeps agreeing with its own draft</strong> · V2 · 32 entries</summary>

**What to try**

Open a new chat. Paste the original request and the draft, leaving out the conversation that produced it. “What did this draft miss? Quote the part of my request it failed to meet. If it meets the request, say so.”

**What to check**

Check each criticism against the request before accepting an edit.

[V2 · 32 entries](evidence/V2.md) · [My work](PRACTICES.md#repeat-a-review-to-measure-what-one-pass-misses)

</details>

<details>
<summary><strong>The chat has lost track of decisions</strong> · C5 · 8 entries</summary>

**What to try**

“Write a short note for the next chat. List the goal, decisions we made, options we ruled out and the next unfinished step.”

**What to check**

Check that your latest correction is there. Paste the note into a new chat.

[C5 · 8 entries](evidence/C5.md)

</details>

[Back to the choices](#-what-do-you-need-help-with)

## Plan a task

Use these before you let AI spend time on the wrong work.

<details>
<summary><strong>It starts before it understands me</strong> · S3 · 5 entries</summary>

**What to try**

“Before you plan the trip, ask me up to three questions that would change the itinerary. Wait for my answers.”

**What to check**

The questions should affect real choices, such as travel time, budget or accessibility.

[S3 · 5 entries](evidence/S3.md)

</details>

<details>
<summary><strong>I keep rewriting the whole report</strong> · S4 · 6 entries</summary>

**What to try**

“Before you draft the report, give me the section headings and the question each one will answer. Wait for my approval.”

**What to check**

Check that the outline covers the decision the reader needs to make.

[S4 · 6 entries](evidence/S4.md)

</details>

<details>
<summary><strong>I want to make the final call</strong> · H1 · 6 entries</summary>

**What to try**

“Compare these two venues on cost, travel time and capacity. Show what I give up with each choice. Let me pick before you draft the invitation.”

**What to check**

You choose which trade-off matters. The invitation should use the venue you chose.

[H1 · 6 entries](evidence/H1.md)

</details>

<details>
<summary><strong>I’m unsure what to hand over</strong> · T2 · 14 entries</summary>

**What to try**

Split the job into work you can check quickly and decisions you need to make yourself. “Extract the deadlines and fees from these three quotes. Show the source line for each and leave the supplier choice to me.”

**What to check**

Open the original quotes and check the terms that affect the decision.

[T2 · 14 entries](evidence/T2.md)

</details>

<details>
<summary><strong>A mistake would mean starting over</strong> · O3 · 3 entries</summary>

**What to try**

Agree on a stopping point before a large task. “Edit the first two product descriptions. Show me the changes and wait for approval before editing the other 48.”

**What to check**

Check the sample and confirm the remaining descriptions are untouched.

[O3 · 3 entries](evidence/O3.md) · [My work](PRACTICES.md#recheck-the-final-wording-after-edits)

</details>

[Back to the choices](#-what-do-you-need-help-with)

## Check an answer

Choose the check that fits the kind of mistake you’re worried about.

<details>
<summary><strong>The formula works only on my example</strong> · V1 · 7 entries</summary>

**What to try**

Keep a few cases with known answers out of the chat. Once you have the formula, run those cases yourself.

**What to check**

Try zero sales, a refund and a normal sale. Compare all three results with your own calculation.

[V1 · 7 entries](evidence/V1.md) · [My work](PRACTICES.md#reserve-unseen-cases-and-decide-when-to-stop)

</details>

<details>
<summary><strong>My plan looks a little too convincing</strong> · V4 · 4 entries</summary>

**What to try**

Give a separate reviewer the plan and its assumptions. “Make the strongest case against this plan. Which assumption could change the decision? Name one piece of evidence that would settle it.”

**What to check**

Verify the objection. Record whether it actually changes your plan.

[V4 · 4 entries](evidence/V4.md) · [My work](PRACTICES.md#challenge-the-draft-for-missing-findings)

</details>

<details>
<summary><strong>I might favour a draft because of who wrote it</strong> · V5 · 12 entries</summary>

**What to try**

Remove the authors’ names. Ask a reviewer to compare both versions, then swap their order in a fresh chat. “Which draft explains the refund policy more accurately? Compare both with the policy and quote any mismatch.”

**What to check**

If the winner changes when you swap the order, inspect the disputed lines yourself.

[V5 · 12 entries](evidence/V5.md) · [My work](PRACTICES.md#spot-check-answers-that-passed)

</details>

<details>
<summary><strong>I get a different answer every time</strong> · V6 · 2 entries</summary>

**What to try**

Repeat the same question with the same material in three fresh chats. Compare one fact that should stay fixed.

**What to check**

If the delivery date changes, check the original order. Three matching guesses can still be wrong.

[V6 · 2 entries](evidence/V6.md) · [My work](PRACTICES.md#repeat-a-review-to-measure-what-one-pass-misses)

</details>

<details>
<summary><strong>There’s too much to check line by line</strong> · V7 · 22 entries</summary>

**What to try**

Check every detail that could change your decision. Then pick a few answers at random, including ones the reviewer approved.

**What to check**

If the same date appears in four rows, trace all four back to the source. One mistake can repeat.

[V7 · 22 entries](evidence/V7.md) · [My work](PRACTICES.md#spot-check-answers-that-passed)

</details>

[Back to the choices](#-what-do-you-need-help-with)

## Fix recurring problems

Use these when the same issue comes up across several tasks.

<details>
<summary><strong>It keeps making the same mistake</strong> · C1 · 19 entries</summary>

**What to try**

Turn the last mistake into a short instruction. Retry the task it got wrong. “Keep all prices in the currency shown in the source. If the currency is missing, mark it unknown.”

**What to check**

Check the original mistake and a second example with a different currency.

[C1 · 19 entries](evidence/C1.md) · [My work](PRACTICES.md#recheck-the-final-wording-after-edits)

</details>

<details>
<summary><strong>It keeps following an old instruction</strong> · C8 · 9 entries</summary>

**What to try**

Review any saved preferences and project notes. Correct outdated instructions where they’re stored. If you use a template, update that too.

**What to check**

Start a new task and check which value it actually uses, such as your preferred currency.

[C8 · 9 entries](evidence/C8.md) · [My work](PRACTICES.md#keep-essential-rules-visible-and-verify-the-output)

</details>

<details>
<summary><strong>Different chats use different requirements</strong> · S7 · 2 entries</summary>

**What to try**

Keep one dated brief with the goal, required details and an example of an acceptable answer. Share the latest copy when you start work. “Check this draft against the attached brief. List any missing requirement and where you looked for it.”

**What to check**

Change one requirement in the brief and check that the next draft follows it.

[S7 · 2 entries](evidence/S7.md) · [My work](PRACTICES.md#give-the-second-checker-a-distinct-question)

</details>

<details>
<summary><strong>I forget which fixes worked</strong> · H3 · No entries</summary>

**What to try**

Keep a three-column note with the mistake, the change you tried and whether the mistake happened again.

**What to check**

A useful entry could read “Invented a deadline / ask for the source line / correct on the next two tasks.”

[H3 · No entries](evidence/H3.md)

</details>

<details>
<summary><strong>I want to learn the skill myself</strong> · H2 · 21 entries</summary>

**What to try**

Give AI one paragraph. Keep a second paragraph for solo practice. “Improve the first paragraph and explain one change that makes it clearer. Leave the next one for me to rewrite.”

**What to check**

Try the same change on the second paragraph without help. Can you explain why it works?

[H2 · 21 entries](evidence/H2.md)

</details>

[Back to the choices](#-what-do-you-need-help-with)

## Compare approaches

Small comparisons help you decide what is worth repeating on your own work.

<details>
<summary><strong>I don’t know which jobs to give AI</strong> · T1 · 3 entries</summary>

**What to try**

Before each task, predict whether you’ll be able to use the result without a major rewrite. Record what happened afterward.

**What to check**

After several tasks, look for work you repeatedly expected to be easy but had to redo.

[T1 · 3 entries](evidence/T1.md)

</details>

<details>
<summary><strong>My instructions have become a wall of text</strong> · S5 · 3 entries</summary>

**What to try**

Try the same task in two fresh chats. In one, cut the background and repetitions but keep every requirement.

**What to check**

Compare both answers against the same checklist. Restore any detail the shorter request needs.

[S5 · 3 entries](evidence/S5.md)

</details>

<details>
<summary><strong>I want to know if a tip works for me</strong> · H4 · 12 entries</summary>

**What to try**

Pick a few typical tasks. Define success before you start, then run each task with and without the tip.

**What to check**

Count fixes, new errors and minutes spent checking. One impressive answer can hide a worse result elsewhere.

[H4 · 12 entries](evidence/H4.md) · [My work](PRACTICES.md#test-the-grader-before-trusting-a-comparison)

</details>

<details>
<summary><strong>I keep tweaking a prompt for one example</strong> · M3 · 7 entries</summary>

**What to try**

Use three old requests to improve your prompt. Save three different requests for the final comparison. Run both prompts on those unseen requests.

**What to check**

Keep the new prompt only if it improves the new examples on the criteria you chose.

[M3 · 7 entries](evidence/M3.md) · [My work](PRACTICES.md#reserve-unseen-cases-and-decide-when-to-stop)

</details>

<details>
<summary><strong>I want to know if generating options helps</strong> · M4 · 21 entries</summary>

**What to try**

Save the first answer. Generate two more. Pick one before you look up the correct answer, then score all three.

**What to check**

Compare your pick with the first answer and the best of the three. Did you actually pick the better one?

[M4 · 21 entries](evidence/M4.md)

</details>

[Back to the choices](#-what-do-you-need-help-with)

## Use multiple chats

These involve separate conversations or access to more than one AI model or setting.

<details>
<summary><strong>Two documents keep getting mixed up</strong> · C6 · 1 entry</summary>

**What to try**

Use a separate chat for each document. Bring the two summaries and their source passages into one chat for comparison. “Summarize only this document. Label each point with the document title and page or section.”

**What to check**

Pick a detail unique to one document and make sure the comparison attributes it correctly.

[C6 · 1 entry](evidence/C6.md) · [My work](PRACTICES.md#give-a-cheaper-model-a-structured-workflow)

</details>

<details>
<summary><strong>One reviewer keeps missing an entire topic</strong> · O1 · 21 entries</summary>

**What to try**

Assign each chat a different part of the review. For an event plan, have one check the budget, another the schedule and another accessibility.

**What to check**

Confirm that someone covered every topic. If you use fewer chats, reassign their work explicitly.

[O1 · 21 entries](evidence/O1.md) · [My work](PRACTICES.md#use-specialist-agents-alongside-general-reviewers)

</details>

<details>
<summary><strong>I need two independent tasks done together</strong> · O4 · 4 entries</summary>

**What to try**

Work on the invitation in one chat and a packing list in another. Give both the same confirmed event details.

**What to check**

Check that dates and location agree. Include the time you spent combining the results when judging time saved.

[O4 · 4 entries](evidence/O4.md)

</details>

<details>
<summary><strong>I want a second opinion from a different AI</strong> · V3 · 12 entries</summary>

**What to try**

If you have access to another model, give it the source and the same draft. Keep the first review private until the second one finishes. “Find claims that go beyond this source. For each one, quote the draft and the closest supporting passage.”

**What to check**

Count only extra problems you can confirm. Two comments about the same error count once.

[V3 · 12 entries](evidence/V3.md) · [My work](PRACTICES.md#keep-an-independent-codex-review)

</details>

<details>
<summary><strong>I use different AI models for different jobs</strong> · M1 · 6 entries</summary>

**What to try**

Try one model for drafting and another for checking. Next time, change only the checker and give it the exact same draft.

**What to check**

Which checker caught more real mistakes? Count false alarms and the work needed to settle them.

[M1 · 6 entries](evidence/M1.md) · [My work](PRACTICES.md#give-a-cheaper-model-a-structured-workflow)

</details>

<details>
<summary><strong>Is the slower setting worth it?</strong> · M2 · 10 entries</summary>

**What to try**

If your app offers effort settings, run the same task on two settings. Keep the model, files and question fixed.

**What to check**

Compare factual mistakes and total time, including corrections. A longer explanation alone earns no extra credit.

[M2 · 10 entries](evidence/M2.md) · [My work](PRACTICES.md#keep-high-effort-for-code-fixes)

</details>

[Back to the choices](#-what-do-you-need-help-with)

## Tools and code

Skip these unless you use saved project instructions, connected tools, coding agents or teams of agents.

<details>
<summary><strong>It misses a rule buried in a long guide</strong> · C4 · 2 entries</summary>

**What to try**

Put a rule that always matters in the standing instructions. Keep occasional details in a separate guide and say when to open it. “Always include units with measurements. For international orders, also check the shipping guide.”

**What to check**

Try one domestic and one international order. Check the units on both and the extra shipping rule on the second.

[C4 · 2 entries](evidence/C4.md) · [My work](PRACTICES.md#keep-essential-rules-visible-and-verify-the-output)

</details>

<details>
<summary><strong>I’m deciding whether to add a tool</strong> · C2 · 28 entries</summary>

**What to try**

Try the same task with the tool switched off and on. For a PDF reader, use a table you’ve already checked by hand.

**What to check**

Compare the extracted rows, totals and time spent correcting them.

[C2 · 28 entries](evidence/C2.md)

</details>

<details>
<summary><strong>It keeps choosing the wrong tool</strong> · C7 · 4 entries</summary>

**What to try**

If you can choose which tools are available, repeat the task with only the ones it needs. For a local file summary, start with the file reader.

**What to check**

Did it use the right document and miss fewer details? Check whether a necessary tool was left out.

[C7 · 4 entries](evidence/C7.md)

</details>

<details>
<summary><strong>AI wrote its own project instructions</strong> · C3 · 11 entries</summary>

**What to try**

Read the suggested file before adopting it. Check every command and path, then try a familiar task with and without the file.

**What to check**

Confirm that the intended tests actually ran. Compare mistakes and time spent.

[C3 · 11 entries](evidence/C3.md)

</details>

<details>
<summary><strong>My AI agents disagree about shared work</strong> · O2 · 4 entries</summary>

**What to try**

If your system lets agents talk directly, try one run where they coordinate and another where one lead passes messages. Keep the assignments fixed.

**What to check**

Count conflicting changes, missed handoffs and the time spent resolving them.

[O2 · 4 entries](evidence/O2.md)

</details>

<details>
<summary><strong>I want to test whether asking for tests first helps</strong> · V8 · 4 entries</summary>

**What to try**

Try the same bug fix twice on separate copies. Add this line to only one request. “First write a test that fails because of the reported bug. Run it, fix the bug, then rerun the test and show both results.”

**What to check**

Check the run order and the actual fix in both copies. A new test file alone doesn’t prove the test failed first.

[V8 · 4 entries](evidence/V8.md) · [My work](PRACTICES.md#test-the-grader-before-trusting-a-comparison)

</details>

[Back to the choices](#-what-do-you-need-help-with)

## How to read the evidence

These are examples of how to try the 37 ideas in the research plan. The exact prompts are illustrations. Some techniques helped in specific tests, some made things worse and others remain open questions.

The topic IDs lead to the external evidence. Links marked “My work” lead to related experiments and lessons. Some connections are indirect. Several entries can come from one study, including results that went against a technique. A higher count does not mean a technique works better. H3 had no entries assigned to it.

The [seven practices I started with](README.md#the-seven-practices-i-started-with) are C8, V2, V3, V4, O1, M1 and M2. See the [initial findings](INITIAL.md) and [later experiments](RESULTS.md) for the measured results.
