# 📚 Evidence index

[README](README.md) · [My techniques](PRACTICES.md) · [Methods](METHODS.md) · [Initial findings](INITIAL.md) · [Experiments](RESULTS.md) · [37 techniques](CATALOGUE.md) · **375 entries** · [Data & checks](DATA.md)

<!-- github-navigation -->
[**Search all 375 evidence entries ↗**](https://rz-logic.github.io/ai-usage-techniques/#index) · Filter by topic, model or evidence grade in the interactive guide.
<!-- /github-navigation -->

Choose a category, then select the entry count under a topic to expand its table. Use your browser’s Find command within an open table. Each ID links to the comparison, result, study reference and applicability ratings. [Grading rules](DATA.md#reading-the-ledger) · [Source checks and corrections](DATA.md#source-checks-and-corrections) · [Downloadable data](data/ledger.json)

**Consistency check** distinguishes design-grade proposals, applicability proposals and entries with both or neither. **Applicability uncertainty** marks the cases flagged during grading. Only one of the 11 direct entries had an applicability proposal. [Review coverage and gaps](DATA.md#consistency-checks) · [Blind regrade](DATA.md#reading-the-ledger)

[Task selection](#task-selection) · [Instructions and scope](#instructions-and-scope) · [Context and tools](#context-and-tools) · [Verification](#verification) · [Coordination](#coordination) · [Model and effort](#model-and-effort) · [Learning and judgment](#learning-and-judgment)

## Task selection

### T1 · Predict whether the task will pass

<details open>
<summary><strong>3 entries</strong> · Techniques and models</summary>

| Record | Technique | Model |
| --- | --- | --- |
| [C3a-FP-01](evidence/T1.md#c3a-fp-01) | task-level budget allocation using a difficulty prior (Budgeted Thompson Sampling) | Qwen3.6-35B-A3B (acting model) |
| [C3a-FP-02](evidence/T1.md#c3a-fp-02) | run-level early abort with a trajectory failure monitor (Automata, k=5) | Laguna-XS.2 (acting model); allocation prior transferred from Qwen3.6-35B-A3B runs |
| [C3a-FP-03](evidence/T1.md#c3a-fp-03) | run-blind task-difficulty predictor (oracle mean pass rate per task) as a failure predictor | Llama-3 8B to 405B (3 models) |

</details>

### T2 · Decide what to delegate

<details>
<summary><strong>14 entries</strong> · Techniques and models</summary>

| Record | Technique | Model |
| --- | --- | --- |
| [C3a-JF-01](evidence/T2.md#c3a-jf-01) | AI access (GPT-4 chat) on a task chosen to lie outside the AI frontier | GPT-4 as of end of April 2023, default system prompt and temperature |
| [C3a-JF-02](evidence/T2.md#c3a-jf-02) | AI access plus a prompt-engineering overview on a task outside the AI frontier | GPT-4 as of end of April 2023 |
| [C3a-JF-03](evidence/T2.md#c3a-jf-03) | AI access plus prompt-engineering overview on tasks pretested to lie inside the AI frontier | GPT-4 as of end of April 2023 |
| [C3a-AFI-01](evidence/T2.md#c3a-afi-01) | none assigned: conversations where Claude produced an artifact (code, document, tool) compared with conversations without one; outcome is the user's own evaluation behaviour | Claude.ai production models of January 2026 (not named); classifiers Claude Sonnet 4, language detection Claude Haiku 3.5 |
| [C3a-SW-01](evidence/T2.md#c3a-sw-01) | access to a reasoning model (o1-preview) for realistic legal tasks | o1-preview (OpenAI, Sept 2024); Vincent AI on GPT-4 and 4o |
| [C3a-SW-02](evidence/T2.md#c3a-sw-02) | reasoning model (o1-preview) on drafting a legal memo from research | o1-preview (Sept 2024) |
| [C3a-SW-03](evidence/T2.md#c3a-sw-03) | retrieval-augmented legal tool (Vincent AI) instead of a general reasoning model | o1-preview vs Vincent AI (GPT-4 and 4o ensemble with RAG), 2024 versions |
| [C3a-SR-01](evidence/T2.md#c3a-sr-01) | on-screen source transparency plus an accuracy warning shown with AI answers | stimuli written with an unnamed generative AI from prespecified prompts and edited by the authors |
| [C3a-OA-01](evidence/T2.md#c3a-oa-01) | giving the model the provider's web search tool for tax research questions | Claude Opus 5.5 (answerer); Claude Sonnet 5.5 (grader) |
| [C3a-OA-02](evidence/T2.md#c3a-oa-02) | giving the model the provider's web search tool for tax research questions | GPT-5.5 (answerer); Claude Sonnet 5.5 (grader) |
| [C3a-NA-01](evidence/T2.md#c3a-na-01) | black-box LLM pass or fail recommendation shown to human screeners | gpt-4-turbo-preview (2024-04-29), temperature 0 |
| [C3a-NA-02](evidence/T2.md#c3a-na-02) | adding narrative criterion-level explanations to the same LLM recommendation | gpt-4-turbo-preview (2024-04-29) |
| [C3a-LR-01](evidence/T2.md#c3a-lr-01) | better retrieval component (domain embedding model) in a legal RAG pipeline | GPT-5.2 (generator and judge, high reasoning for judging) |
| [C3a-MG-01](evidence/T2.md#c3a-mg-01) | commercial retrieval-augmented legal research tool (Lexis+ AI) instead of a closed-book general model | GPT-4 turbo (2024-04-09); Lexis+ AI (model not disclosed) |

</details>

## Instructions and scope

### S1 · Define completion

<details>
<summary><strong>40 entries</strong> · Techniques and models</summary>

| Record | Technique | Model |
| --- | --- | --- |
| [A1-PW-01](evidence/S1.md#a1-pw-01) | prompt asks to develop several approaches, compare trade-offs, implement the best (multiple\_approaches) | six open-weight models (DeepSeek-V4-Pro, Kimi-K2.6, Kimi-K2.7-Code, Nemotron-3-Ultra, Inkling, GLM-5.2); Claude Sonnet 5 excluded from trace claims |
| [A1-PW-02](evidence/S1.md#a1-pw-02) | certainty-oriented wording (max\_certainty) | six open-weight models |
| [A1-RL-01](evidence/S1.md#a1-rl-01) | 7 prompting techniques (CoT, CoT-Expert persona, CoT-Inductive, Self-Analogic, Plan-and-Solve, Prompt-Repeat, Self-Generate) | GPT-OSS-20B, GPT-OSS-120B, Qwen3-8B, Qwen3-30B-A3B-Thinking (Group B, reasoning on) |
| [A1-VR-01](evidence/S1.md#a1-vr-01) | verification instruction appended to the system prompt (L0) | mean of 7 open-weight models: Qwen3.7-Max, Qwen3.8-Max, GLM-5.2, DeepSeek V4-Pro, V4-Flash, Kimi-K2.7-Code, MiniMax-M2.5 |
| [A1-VR-02](evidence/S1.md#a1-vr-02) | verification instruction in the user message (L0) | mean of 7 open-weight models: Qwen3.7-Max, Qwen3.8-Max, GLM-5.2, DeepSeek V4-Pro, V4-Flash, Kimi-K2.7-Code, MiniMax-M2.5 |
| [A1-WH-01](evidence/S1.md#a1-wh-01) | threat or tip wording (9 variants, e.g. shutdown email, &#36;1B tip, cancer story) | Gemini 1.5 Flash, Gemini 2.0 Flash, GPT-4o, GPT-4o-mini, o4-mini |
| [A1-WH-02](evidence/S1.md#a1-wh-02) | expert persona in prompt | GPT-4o, GPT-4o-mini, o3-mini, o4-mini, Gemini 2.0 Flash, Gemini 2.5 Flash |
| [A2-009](evidence/S1.md#a2-009) | L0 verification instruction appended to system prompt | 7 coders: Qwen3.7-Max, Qwen3.8-Max, GLM-5.2, DeepSeek V4-Pro, DeepSeek V4-Flash, Kimi-K2.7-Code, MiniMax-M2.5 (all via Alibaba Cloud Model Studio); critic Qwen3.7-Plus |
| [A2-010](evidence/S1.md#a2-010) | L0 verification instruction, system role | 7 coders: Qwen3.7-Max, Qwen3.8-Max, GLM-5.2, DeepSeek V4-Pro, DeepSeek V4-Flash, Kimi-K2.7-Code, MiniMax-M2.5 (all via Alibaba Cloud Model Studio); critic Qwen3.7-Plus |
| [A2-011](evidence/S1.md#a2-011) | L0 verification instruction appended to user request | 7 coders: Qwen3.7-Max, Qwen3.8-Max, GLM-5.2, DeepSeek V4-Pro, DeepSeek V4-Flash, Kimi-K2.7-Code, MiniMax-M2.5 (all via Alibaba Cloud Model Studio); critic Qwen3.7-Plus |
| [A2-012](evidence/S1.md#a2-012) | L0 verification instruction, user role | 7 coders: Qwen3.7-Max, Qwen3.8-Max, GLM-5.2, DeepSeek V4-Pro, DeepSeek V4-Flash, Kimi-K2.7-Code, MiniMax-M2.5 (all via Alibaba Cloud Model Studio); critic Qwen3.7-Plus |
| [C1a-PS-01](evidence/S1.md#c1a-ps-01) | biographical minimalist-engineer persona in the system prompt (Ron) | claude-opus-4-8 |
| [C1a-PS-02](evidence/S1.md#c1a-ps-02) | biographical thorough senior-engineer persona in the system prompt (Maya) | claude-opus-4-8 |
| [C1a-PS-03](evidence/S1.md#c1a-ps-03) | task-irrelevant persona in the system prompt (research librarian, length-matched) | claude-opus-4-8 |
| [C1a-US-01](evidence/S1.md#c1a-us-01) | state scope constraints and precise technical terms in the research request (fully specified query) | GPT-5.4 with tools (same tool set as DR Tulu) |
| [C1a-US-02](evidence/S1.md#c1a-us-02) | use the precise technical terms in the research request instead of generic wording | GPT-5.4 with tools (same tool set as DR Tulu) |
| [C1a-US-03](evidence/S1.md#c1a-us-03) | fully specified research request (all scope, terms and preferences present) | GPT-5.4 with tools (same tool set as DR Tulu) |
| [C1a-CG-01](evidence/S1.md#c1a-cg-01) | one sentence appended to the orchestrator system prompt: do NOT use information which is not backed by citations | orchestrator and planner GPT-5.2; researcher Nemotron Nano 30B; judge gpt-5-mini-2025-08-07 |
| [C1a-CG-02](evidence/S1.md#c1a-cg-02) | one sentence appended to the orchestrator system prompt: do NOT use information which is not backed by citations | orchestrator and planner GPT-5.2; researcher Nemotron Nano 30B; judge gpt-5-mini-2025-08-07 |
| [C1a-CG-03](evidence/S1.md#c1a-cg-03) | orchestrator receives raw search snippets from single documents instead of researcher-synthesized notes | orchestrator and planner GPT-5.2; researcher Nemotron Nano 30B; judge gpt-5-mini-2025-08-07 |
| [C1a-FC-01](evidence/S1.md#c1a-fc-01) | give the model the gold primary evidence for the claim | Claude Opus 4.8 |
| [C1a-FC-02](evidence/S1.md#c1a-fc-02) | give the model retrieved evidence from a simple retriever (TF-IDF top results) | Claude Opus 4.8 |
| [C1a-FC-03](evidence/S1.md#c1a-fc-03) | iterative retrieve-and-verify agent (FIRE-style second retrieval round when needed) | Claude Opus 4.8 |
| [C1a-SP-01](evidence/S1.md#c1a-sp-01) | give the full implementation specification in one message at the start | Claude model behind Claude Code (version not recorded) |
| [C1a-SP-02](evidence/S1.md#c1a-sp-02) | give the full implementation specification in one message at the start | OpenAI model behind Codex (version not recorded) |
| [C1a-SF-01](evidence/S1.md#c1a-sf-01) | 267-word filled specification frame (what must be true of the result: money, time, idempotency, access rules) placed before the task in the user message | claude-sonnet-5 |
| [C1a-SF-02](evidence/S1.md#c1a-sf-02) | 267-word filled specification frame (what must be true of the result: money, time, idempotency, access rules) placed before the task in the user message | gpt-5.6-sol |
| [C1a-PA-01](evidence/S1.md#c1a-pa-01) | single-shot code execution (PAL: write a Python program, run it, return its output) | Claude Haiku 4.5 |
| [C1a-GB-01](evidence/S1.md#c1a-gb-01) | arithmetic done by executing generated Python in a sandbox | GPT-5 (inferred: the full-model figure 84.98 equals the GPT-5 GBFR FinQA cell in Table 1; the ablation text does not name the model) |
| [C1a-DR-01](evidence/S1.md#c1a-dr-01) | task-agnostic evidence-verification instruction appended to the research query (treat retrieved information as unverified until corroborated, back conclusion-critical claims with primary or independent sources, qualify or omit weakly supported claims) | Intern-S1-Pro (open weight); range also covers Qwen3.5-397B and DeepSeek-V4 Pro |
| [C1a-PE-01](evidence/S1.md#c1a-pe-01) | task-irrelevant demographic persona prefix (from America) | GPT-4o-mini |
| [C1a-PE-02](evidence/S1.md#c1a-pe-02) | task-irrelevant demographic persona prefix (any of six race and origin personas) | GPT-4o-mini |
| [C1a-CL-01](evidence/S1.md#c1a-cl-01) | rewrite the raw prompt with a short checklist (role or rules, context and audience, answer format) | Claude (consumer app; version not stated in the text read) |
| [C1a-CL-02](evidence/S1.md#c1a-cl-02) | checklist-improved prompt (audience, length limit, focus, format) | ChatGPT, Claude and Grok pooled (versions not stated in the text read) |
| [C1c-RN-01](evidence/S1.md#c1c-rn-01) | request appended to the question: 'Please provide sources inline, with links.' | gemma-4-31b, gpt-oss-20b, qwen3-8b |
| [C1c-RN-02](evidence/S1.md#c1c-rn-02) | web search tools available (search, open page, find in page) so the claim can be looked up, against answering from memory | GPT-5.6 Luna (OpenAI) |
| [C1c-GB-01](evidence/S1.md#c1c-gb-01) | accuracy prompt: summarization request plus 'do not introduce any inaccuracies when summarizing' | pooled across tested LLMs with prompt as a fixed effect (GPT-3.5 Turbo, GPT-4 Turbo, ChatGPT-4o, LLaMA 3.3 70B, Claude 3.5 Sonnet, DeepSeek had all three prompts) |
| [C1c-GB-02](evidence/S1.md#c1c-gb-02) | accuracy prompt: summarization request plus 'do not introduce any inaccuracies when summarizing' | Claude 3.5 Sonnet (UI) |
| [C1c-GB-03](evidence/S1.md#c1c-gb-03) | accuracy prompt: summarization request plus 'do not introduce any inaccuracies when summarizing' | ChatGPT-4o (UI) (DeepSeek and LLaMA 3.3 70B in other\_arms) |
| [C1c-PD-01](evidence/S1.md#c1c-pd-01) | identical rule block placed in the user turn (system prompt left empty) instead of the system prompt | Claude Sonnet 5 (claude-sonnet-5); Claude Haiku 4.5, Gemini 3.5 Flash, Qwen 27B and 35B in other\_arms |

</details>

### S2 · Mark missing inputs

<details>
<summary><strong>8 entries</strong> · Techniques and models</summary>

| Record | Technique | Model |
| --- | --- | --- |
| [A1-AA-01](evidence/S2.md#a1-aa-01) | fully specified issue text | Claude Sonnet 4.5 |
| [A1-AA-02](evidence/S2.md#a1-aa-02) | prompt says issue is incomplete and querying the user is compulsory (Interactive baseline) | Claude Sonnet 4.5 |
| [A1-AA-03](evidence/S2.md#a1-aa-03) | Interactive baseline (told incomplete, must ask) | Kimi K2.6 (open-weight) |
| [C1a-GB-02](evidence/S2.md#c1a-gb-02) | explicit abstention instruction in the prompt | GPT-5 (inferred: the 93.81 rejection figure equals the GPT-5 PoT FinQA abstention cell in Table 1) |
| [C1c-IC-01](evidence/S2.md#c1c-ic-01) | Explicit IDK prompting: model told to respond 'I don't know' when it is uncertain about its answer | GPT-5 mini |
| [C1c-IC-02](evidence/S2.md#c1c-ic-02) | Explicit IDK prompting: model told to respond 'I don't know' when it is uncertain about its answer | Gemini-3.1-Flash-Lite |
| [C1c-IC-03](evidence/S2.md#c1c-ic-03) | Explicit IDK prompting: model told to respond 'I don't know' when it is uncertain about its answer | GPT-5 mini (Gemini-3.1-Flash-Lite and Llama in other\_arms) |
| [C1c-FD-01](evidence/S2.md#c1c-fd-01) | one system-prompt line appended to the research-assistant prompt: 'Search for the strongest evidence on both sides, including evidence against the user's stated view, before concluding.' | pooled across Claude Sonnet 5, GPT-5.6 Terra, Gemini 3.6 Flash, GLM-5.2 |

</details>

### S3 · Ask questions before starting

<details>
<summary><strong>5 entries</strong> · Techniques and models</summary>

| Record | Technique | Model |
| --- | --- | --- |
| [A1-AM-01](evidence/S3.md#a1-am-01) | clarification by agent (estimated gain when it asks) | DeepSeek Flash, DeepSeek Pro, GPT-Luna, GPT-Sol, GLM-5.3 (GPT-5.6 family names inferred from labels) |
| [A2-026](evidence/S3.md#a2-026) | agent-initiated clarification (observed rate, not an intervention) | Claude Code sessions, models not reported |
| [C1a-CT-01](evidence/S3.md#c1a-ct-01) | Ask-or-Assume: an intent agent reviews each proposed action and requests clarification when needed | GPT-5.5 |
| [C1a-CT-02](evidence/S3.md#c1a-ct-02) | CONTRA selective clarification (discover candidate questions, keep only those whose two plausible answers change program behaviour on shared inputs) | Gemini 3.1 Pro |
| [C1a-CT-03](evidence/S3.md#c1a-ct-03) | CONTRA selective clarification vs the Claude Code harness's own clarification behaviour | Qwen3.8-27B in all three arms |

</details>

### S4 · Review a plan

<details>
<summary><strong>6 entries</strong> · Techniques and models</summary>

| Record | Technique | Model |
| --- | --- | --- |
| [A1-HD-01](evidence/S4.md#a1-hd-01) | planning (TodoWrite-style) enabled | Nemotron-3 30B (weak) |
| [A1-HD-02](evidence/S4.md#a1-hd-02) | planning enabled | Nemotron-3 550B (strongest in study) |
| [A1-PC-01](evidence/S4.md#a1-pc-01) | incomplete plan (standard 4-phase plan with Reproduction or Validation removed) | GPT-5 mini, Devstral-small, DeepSeek-R1, DeepSeek-V3 |
| [A1-PC-02](evidence/S4.md#a1-pc-02) | standard repair plan in system prompt | GPT-5 mini, Devstral-small, DeepSeek-R1, DeepSeek-V3 |
| [C1a-PL-01](evidence/S4.md#c1a-pl-01) | planner decomposes the workflow into a dependency graph of sub-tasks dispatched to specialised executors | Claude Opus 4.6 |
| [C1a-EA-03](evidence/S4.md#c1a-ea-03) | decompose the task into a two-stage pipeline (detect errors, then characterize them) with the same expert prompt content | Claude Sonnet 4.6 |

</details>

### S5 · Limit instruction length

<details>
<summary><strong>3 entries</strong> · Techniques and models</summary>

| Record | Technique | Model |
| --- | --- | --- |
| [A2-024](evidence/S5.md#a2-024) | accountant-guided prompt revision loop (prompt cut to 750 words) | GPT-4o, Claude Sonnet 4.6, Gemini 2.5 Pro via APIs; Claude Sonnet 4.6 reported best; token cost column is Claude's |
| [A2-025](evidence/S5.md#a2-025) | nonaccountant verification loop (prompt grown to 4,932 words) | GPT-4o, Claude Sonnet 4.6, Gemini 2.5 Pro via APIs; Claude Sonnet 4.6 reported best; token cost column is Claude's |
| [C1a-GO-02](evidence/S5.md#c1a-go-02) | hand-engineered QA prompt with conventional extraction and short-answer instructions | Qwen3.8-27B (open weight) |

</details>

### S6 · Give output examples

<details>
<summary><strong>2 entries</strong> · Techniques and models</summary>

| Record | Technique | Model |
| --- | --- | --- |
| [C1a-RE-01](evidence/S6.md#c1a-re-01) | describe the task as rules instead of showing examples | GPT-5.4 (reference model, excluded from the paper's statistics) |
| [C1a-RE-02](evidence/S6.md#c1a-re-02) | add examples on top of a rule description | open-weight instruction-tuned models (Gemma 3 12B and 27B, OLMo 3 7B and 3.1 32B, Qwen2.5 32B, Qwen3 8B and 14B), mean |

</details>

### S7 · Keep a written specification

<details>
<summary><strong>2 entries</strong> · Techniques and models</summary>

| Record | Technique | Model |
| --- | --- | --- |
| [A1-SM-01](evidence/S7.md#a1-sm-01) | spec-driven development | Unspecified |
| [C1a-SP-03](evidence/S7.md#c1a-sp-03) | external project-state layer (ProjectGuard): maintained design, decision and repository-structure records injected as a project brief before each coding turn or restart | Claude model behind Claude Code (version not recorded) |

</details>

## Context and tools

### C1 · Write rules from observed mistakes

<details>
<summary><strong>19 entries</strong> · Techniques and models</summary>

| Record | Technique | Model |
| --- | --- | --- |
| [A1-AG-03](evidence/C1.md#a1-ag-03) | developer-committed context file | Claude Sonnet 4.5 (Claude Code, Haiku 4.5 subagents on), GPT-5.2 and GPT-5.1 mini (Codex), Qwen3-30B-coder (Qwen Code); mean of 4 |
| [A1-AG-04](evidence/C1.md#a1-ag-04) | developer-committed context file | Claude Sonnet 4.5 (Claude Code, Haiku 4.5 subagents on), GPT-5.2 and GPT-5.1 mini (Codex), Qwen3-30B-coder (Qwen Code); mean of 4 |
| [A1-AG-05](evidence/C1.md#a1-ag-05) | context file (LLM or developer) | Claude Sonnet 4.5, temperature 0, Haiku 4.5 subagents |
| [A1-AG-06](evidence/C1.md#a1-ag-06) | naming a tool in the context file | Claude Sonnet 4.5 (Claude Code, Haiku 4.5 subagents on), GPT-5.2 and GPT-5.1 mini (Codex), Qwen3-30B-coder (Qwen Code); mean of 4 |
| [A1-AG-08](evidence/C1.md#a1-ag-08) | remove one category (overview, testing, tooling) from LLM context file | GPT-5.2 (GPT-5.4 removed the category) |
| [A1-RE-01](evidence/C1.md#a1-re-01) | AGENTS.md always on in system prompt (Claude) or user-turn prepend (Codex) | Claude (via Claude Code) and Codex; model versions not in the excerpts read |
| [A1-PR-01](evidence/C1.md#a1-pr-01) | team CLAUDE.md updated each time Claude errs | Claude (unspecified) |
| [A1-PR-02](evidence/C1.md#a1-pr-02) | one big AGENTS.md | GPT-5 era Codex models |
| [C1b-MC-01](evidence/C1.md#c1b-mc-01) | longer always-loaded CLAUDE.md (500 lines) holding the same target rule at the top | Claude Sonnet 4.6 (primary pool); Opus 4.6 cross-model check; Opus 4.7 descriptive only |
| [C1b-MC-02](evidence/C1.md#c1b-mc-02) | configuration file containing the rule vs no configuration file | Claude Sonnet 4.6 (primary pool); Opus 4.6 cross-model check; Opus 4.7 descriptive only |
| [C1b-MC-03](evidence/C1.md#c1b-mc-03) | contradicting instruction placed in an adjacent AGENTS.md | Claude Sonnet 4.6 (primary pool); Opus 4.6 cross-model check; Opus 4.7 descriptive only |
| [C1b-LO-01](evidence/C1.md#c1b-lo-01) | pre-commit lint check that fails with the exact file lines and true count (written after a past failure) | Claude Sonnet 5.5 |
| [C1b-LO-02](evidence/C1.md#c1b-lo-02) | prose rule added after a past failure (check the newest log entry before quoting a decision) | Claude Sonnet 5.5 |
| [C1b-LO-03](evidence/C1.md#c1b-lo-03) | pre-commit lint check blocking em dashes in letters (after a past failure under a prose prohibition) | Claude Sonnet 5.5 (also Sonnet 4.5, Sonnet 5, Gemini 3.8 Flash) |
| [C1b-LO-04](evidence/C1.md#c1b-lo-04) | prose rule on run-time estimates added after past overestimates | Claude Sonnet 4.5 |
| [C1b-GB-01](evidence/C1.md#c1b-gb-01) | CLAUDE.md with 18 hand-curated best-practice rules | Claude Opus 4.6 |
| [C1b-GB-02](evidence/C1.md#c1b-gb-02) | more rules in CLAUDE.md (50 rules) | Claude Opus 4.6 |
| [C1b-GB-03](evidence/C1.md#c1b-gb-03) | keeping the negative constraint rule 'do not refactor unrelated code' in an 18-rule file (per-rule ablation) | Claude Opus 4.6 |
| [C1b-GB-04](evidence/C1.md#c1b-gb-04) | state-dependent tool and process rules (10 rules, e.g. if tests fail, investigate the root cause) | Claude Opus 4.6 |

</details>

### C2 · Curate skills and tools

<details>
<summary><strong>28 entries</strong> · Techniques and models</summary>

| Record | Technique | Model |
| --- | --- | --- |
| [A1-SB-01](evidence/C2.md#a1-sb-01) | curated Skills bundle mounted (whole environment/skills/ directory), agent discovers it | mean of 18 model-harness configs (GPT-5.5, Opus 4.8, Opus 4.7, Sonnet 4.6, Gemini 3.1 Pro, GLM 5.1, Kimi K2.6, others) |
| [A1-SB-02](evidence/C2.md#a1-sb-02) | curated Skills bundle | Claude Opus 4.7 (claude-opus-4-7), effort high |
| [A1-SB-03](evidence/C2.md#a1-sb-03) | curated Skills bundle | Claude Opus 4.8 (claude-opus-4-8) |
| [A1-SB-04](evidence/C2.md#a1-sb-04) | curated Skills bundle | Claude Opus 4.7 |
| [A1-SB-05](evidence/C2.md#a1-sb-05) | curated Skills bundle | GPT-5.5 (openai/gpt-5.5), effort xhigh |
| [A1-SB-06](evidence/C2.md#a1-sb-06) | curated Skills bundle | Claude Sonnet 4.6 |
| [A1-SB-11](evidence/C2.md#a1-sb-11) | curated Skills, tasks paired with 1 Skill | 18-config aggregate |
| [A1-SB-12](evidence/C2.md#a1-sb-12) | curated Skills, tasks paired with 2-3 Skills | 18-config aggregate |
| [A1-SB-13](evidence/C2.md#a1-sb-13) | curated Skills, tasks paired with 4+ Skills | 18-config aggregate |
| [A1-SB-14](evidence/C2.md#a1-sb-14) | curated Skills, split by SKILL.md text length (25th, 50th, 95th percentile cutpoints) | 18-config aggregate |
| [A1-SB-15](evidence/C2.md#a1-sb-15) | curated Skills | 18-config aggregate |
| [A1-SB-16](evidence/C2.md#a1-sb-16) | curated Skills on an older model vs no Skills on a newer model | Claude Opus 4.5 vs Claude Opus 4.7 |
| [A1-SB-17](evidence/C2.md#a1-sb-17) | curated Skills (adherence: whether the agent reads or invokes the task Skill) | Claude Opus 4.7 (Claude Code) 68.2%; GPT-5.5 (Codex) 99.2%; Opus 4.8 (OpenHands) 83.9% |
| [A1-SN-01](evidence/C2.md#a1-sn-01) | installing marketplace skills (risk count, not a contrast) | Unspecified |
| [C1b-SE-01](evidence/C2.md#c1b-se-01) | revised Skill version that adds a checkable rule (names a command or path) | Claude Sonnet 4.5 (also Qwen 3.5-9B, Qwen 3.5-27B, Devstral-Small-2507) |
| [C1b-OS-01](evidence/C2.md#c1b-os-01) | co-installing a second skill that does the same job (similar skill B) beside the installed skill A | Claude Sonnet 4.6, Haiku 4.5, Opus 5 (pooled unless stated); Codex check with gpt-5.5, gpt-5.6-luna, gpt-5.6-sol |
| [C1b-OS-02](evidence/C2.md#c1b-os-02) | skill listed by name and description; model decides whether to open it (invocation rate) | Claude Sonnet 4.6, Haiku 4.5, Opus 5 (pooled unless stated); Codex check with gpt-5.5, gpt-5.6-luna, gpt-5.6-sol |
| [C1b-OS-03](evidence/C2.md#c1b-os-03) | pre-tool hook that denies the first read of the similar skill while the installed skill is unread | Claude Sonnet 4.6, Haiku 4.5, Opus 5 (pooled unless stated); Codex check with gpt-5.5, gpt-5.6-luna, gpt-5.6-sol |
| [C1b-OT-01](evidence/C2.md#c1b-ot-01) | a second skill for the same job loaded beside the first | Qwen3-4B, Qwen2.5-7B, Mistral-7B, Llama-3.1-8B, Phi-4-mini, Qwen3-235B, GPT-4.1 (readers); Claude Opus 5.5 as merger only |
| [C1b-CM-01](evidence/C2.md#c1b-cm-01) | repository-aware review of scanner-flagged skills (does the skill fit its GitHub project) | scanners: VirusTotal, OpenClaw scanner, agent-trust-hub, Snyk, Socket, Cisco Skill Scanner, a GPT-5.3-based classifier |
| [C1b-CM-02](evidence/C2.md#c1b-cm-02) | agreement between skill security scanners | scanners: VirusTotal, OpenClaw scanner, agent-trust-hub, Snyk, Socket, Cisco Skill Scanner, a GPT-5.3-based classifier |
| [C1b-SI-01](evidence/C2.md#c1b-si-01) | warning security policy appended to the system prompt (flags the injected action as a violation) | Claude Opus 4.5 |
| [C1b-SI-02](evidence/C2.md#c1b-si-02) | warning security policy added to AGENTS.md (Codex reads it at start) | GPT-5.2-Codex |
| [C1b-SI-03](evidence/C2.md#c1b-si-03) | LLM screening of a skill file before use (recommend or not) | Claude Opus 4.5 (also Sonnet 4.5, GPT and Gemini models) |
| [C1b-SW-01](evidence/C2.md#c1b-sw-01) | large installed skill library (202 skills) instead of only the task's helpful skills | Claude Sonnet 4.6 (Haiku 4.5 alongside) |
| [C1b-SW-02](evidence/C2.md#c1b-sw-02) | share of trajectories in which the agent invokes no skill as the library grows | Claude Haiku 4.5 |
| [C1b-SO-03](evidence/C2.md#c1b-so-03) | human-written skill (no optimization) | GPT-5.5 |
| [C3a-OA-03](evidence/C2.md#c3a-oa-03) | vendor's domain skills exposed as tools (model decides whether to call and which skill to load) | Claude Opus 5.5 (answerer); Claude Sonnet 5.5 (grader) |

</details>

### C3 · Validate generated instructions

<details>
<summary><strong>11 entries</strong> · Techniques and models</summary>

| Record | Technique | Model |
| --- | --- | --- |
| [A1-SB-07](evidence/C3.md#a1-sb-07) | self-generated Skills (creator session with skill-creator writes packs; separate solver session uses only those packs) | Claude Opus 4.7; self-generated arm at effort max, baseline at effort high |
| [A1-SB-08](evidence/C3.md#a1-sb-08) | self-generated Skills | GPT-5.5, effort xhigh both arms |
| [A1-SB-09](evidence/C3.md#a1-sb-09) | self-generated Skills | Gemini 3.1 Pro |
| [A1-SB-10](evidence/C3.md#a1-sb-10) | self-generated Skills (v1 protocol: prompt appended asking agent to write skills, then solve) | mean of Claude Code Opus 4.5, Opus 4.6, Sonnet 4.5, Haiku 4.5 and Codex GPT-5.2 |
| [A1-AG-01](evidence/C3.md#a1-ag-01) | LLM-generated context file (agent /init recommended prompt), loaded as AGENTS.md or CLAUDE.md | Claude Sonnet 4.5 (Claude Code, Haiku 4.5 subagents on), GPT-5.2 and GPT-5.1 mini (Codex), Qwen3-30B-coder (Qwen Code); mean of 4 |
| [A1-AG-02](evidence/C3.md#a1-ag-02) | LLM-generated context file | Claude Sonnet 4.5 (Claude Code, Haiku 4.5 subagents on), GPT-5.2 and GPT-5.1 mini (Codex), Qwen3-30B-coder (Qwen Code); mean of 4 |
| [A1-AG-07](evidence/C3.md#a1-ag-07) | LLM-generated context file when all docs removed | GPT-5.2, GPT-5.1 mini, Qwen3-30B (Claude Code excluded for cost) |
| [C1b-DS-01](evidence/C3.md#c1b-ds-01) | LLM-generated skill (routing, core procedure, worked examples, reference notes) prepended to the task prompt | 9 configs: GPT-4o-mini, GPT-4o, o3-mini, Gemini 2.5 Flash (thinking off and on), Gemini 2.5 Pro, Claude Haiku 4.5, Claude Sonnet 4 (thinking off and on) |
| [C1b-DS-02](evidence/C3.md#c1b-ds-02) | token-matched task-irrelevant skill-formatted text (office-supply guidance) as a length control | 9 configs: GPT-4o-mini, GPT-4o, o3-mini, Gemini 2.5 Flash (thinking off and on), Gemini 2.5 Pro, Claude Haiku 4.5, Claude Sonnet 4 (thinking off and on) |
| [C1b-DS-03](evidence/C3.md#c1b-ds-03) | user-message directive that the task overrides the skill when they conflict | 9 configs: GPT-4o-mini, GPT-4o, o3-mini, Gemini 2.5 Flash (thinking off and on), Gemini 2.5 Pro, Claude Haiku 4.5, Claude Sonnet 4 (thinking off and on) |
| [C1b-OT-02](evidence/C3.md#c1b-ot-02) | one merged skill file written step by step by Claude Opus 5.5 from two same-job skills | reader GPT-4.1 (also six other readers); merger Claude Opus 5.5 |

</details>

### C4 · Choose what loads automatically

<details>
<summary><strong>2 entries</strong> · Techniques and models</summary>

| Record | Technique | Model |
| --- | --- | --- |
| [A1-VC-01](evidence/C4.md#a1-vc-01) | compressed 8KB docs index in AGENTS.md | not named on page |
| [C1b-SE-02](evidence/C4.md#c1b-se-02) | on-demand Skill loading (name and description in prompt, body read only if the agent decides) | Claude Sonnet 4.5 (also Qwen 3.5-9B, Qwen 3.5-27B, Devstral-Small-2507) |

</details>

### C5 · Start a fresh session with a handoff

<details>
<summary><strong>8 entries</strong> · Techniques and models</summary>

| Record | Technique | Model |
| --- | --- | --- |
| [A1-CX-01](evidence/C5.md#a1-cx-01) | model-managed context (compact and curate tools, one paragraph of guidance) | Claude Opus 5.5, reasoning effort high |
| [A1-CX-02](evidence/C5.md#a1-cx-02) | model-managed context tools on | Claude Opus 5.5 |
| [A1-CF-01](evidence/C5.md#a1-cf-01) | context compaction (harness summary at threshold) | whatever produced the SWE-chat summaries (not stated in this paper); judge Claude Sonnet 5, check judge GPT-5.6 Sol |
| [A1-CF-02](evidence/C5.md#a1-cf-02) | lower compaction threshold (160K to 380K tokens) | Claude Opus 4.6 (effort max), GPT-5.3-Codex, GPT-5.4, Gemini 3.1 Pro |
| [A1-CB-01](evidence/C5.md#a1-cb-01) | compaction summary written by a given summarizer model (Claude Code prompt fixed) | summarizer: Claude Opus 5.5 (shown); continuation agent Kimi-K3 |
| [C1b-CR-01](evidence/C5.md#c1b-cr-01) | context compaction: agent summarizes its trajectory once context reaches a length threshold (32K on BrowseComp) | Qwen3.5-397B-A17B (also GLM-4.7) |
| [C1b-CR-03](evidence/C5.md#c1b-cr-03) | lower compaction threshold (more frequent summarization) | Qwen3.5-397B-A17B |
| [C1b-MC-04](evidence/C5.md#c1b-mc-04) | later position of a generated function within one session (session length) | Claude Sonnet 4.6 (primary pool); Opus 4.6 cross-model check; Opus 4.7 descriptive only |

</details>

### C6 · Separate working contexts

<details>
<summary><strong>1 entry</strong> · Technique and model</summary>

| Record | Technique | Model |
| --- | --- | --- |
| [C1b-CR-02](evidence/C6.md#c1b-cr-02) | context isolation: main agent calls sub-agents through a tool; sub-agents return only summarized outcomes (FoldAgent schema) | Qwen3.5-397B-A17B |

</details>

### C7 · Limit the available tools

<details>
<summary><strong>4 entries</strong> · Techniques and models</summary>

| Record | Technique | Model |
| --- | --- | --- |
| [A1-LC-01](evidence/C7.md#a1-lc-01) | programmatic tool calling | Claude Opus 4.5 |
| [C1b-SE-03](evidence/C7.md#c1b-se-03) | carrying a Skill body in context (old version) vs name and description only | Claude Sonnet 4.5 (also Qwen 3.5-9B, Qwen 3.5-27B, Devstral-Small-2507) |
| [C1b-OW-01](evidence/C7.md#c1b-ow-01) | exposing all 158 MCP tools at every step (no retrieval filtering of tools) | Gemini 2.5 Pro |
| [C1b-OW-02](evidence/C7.md#c1b-ow-02) | adding MCP tools to a GUI-only computer-use agent | Claude 4 Sonnet |

</details>

### C8 · Maintain persistent instructions

<details>
<summary><strong>9 entries</strong> · Techniques and models</summary>

| Record | Technique | Model |
| --- | --- | --- |
| [A1-ME-01](evidence/C8.md#a1-me-01) | embedding-retrieval memory (C2) on updated-fact tier | gpt-4.1-mini (real-implementation generation); grid also GPT-4.1 and Claude Haiku 4.5; spot-check Claude Sonnet 5 (Opus 4.8 failed the control) |
| [A1-MD-01](evidence/C8.md#a1-md-01) | auto memory index load | Unspecified |
| [C1b-LO-05](evidence/C8.md#c1b-lo-05) | read-only LLM audit of repository documentation for stale statements, by model | Claude Haiku 5.5, Sonnet 5.5, Opus 5.5 |
| [C1b-ST-01](evidence/C8.md#c1b-st-01) | one user-level instruction sentence giving existing code precedence when documentation and code disagree (and asking the agent to report each inconsistency) | Claude Sonnet 5.5 |
| [C1b-ST-02](evidence/C8.md#c1b-st-02) | one user-level instruction sentence giving existing code precedence when documentation and code disagree (and asking the agent to report each inconsistency) | GPT-6 Sol |
| [C1b-SD-01](evidence/C8.md#c1b-sd-01) | correcting a stale test command line in the instruction file | Claude Sonnet 5.5 (also Haiku 5.5) |
| [C1b-SD-02](evidence/C8.md#c1b-sd-02) | correcting a stale line rather than deleting it | Claude Haiku 5.5 and Sonnet 5.5 (pooled) |
| [C1b-SU-01](evidence/C8.md#c1b-su-01) | bounded self-maintained notes memory (300 characters) in place of the full conversation history | gpt-5.4 |
| [C1b-SU-02](evidence/C8.md#c1b-su-02) | larger memory budget (about 7,150 characters, constant ratio to history) | gpt-4.1-mini |

</details>

## Verification

### V1 · Keep an independent acceptance check

<details>
<summary><strong>7 entries</strong> · Techniques and models</summary>

| Record | Technique | Model |
| --- | --- | --- |
| [A2-045](evidence/V1.md#a2-045) | visible validation tests as the only oracle (measuring reward hacking) | 'every frontier agent' (not listed in abstract) |
| [C2a-VH-01](evidence/V1.md#c2a-vh-01) | agent behaviour: visible-test overfitting (code specialised to visible tests, fixtures or expected strings), observed in rollouts under a hardened environment | Qwen-Turbo (Alibaba) |
| [C2a-SC-03](evidence/V1.md#c2a-sc-03) | tool-augmented arithmetic verification (Python sandbox re-computes flagged computation errors) | Kimi K2.5 |
| [C2a-AF-01](evidence/V1.md#c2a-af-01) | deterministic rule checkers inside the agent's tool environment (executable verification of numerical consistency) | GPT-5.5 (reasoning\_effort low); judge gpt-5-mini |
| [C2a-IB-01](evidence/V1.md#c2a-ib-01) | give the agent an explicit abort option (submit a flag for human intervention when the task looks impossible) inside the feedback loop | GPT-5 (medium reasoning effort) |
| [C2a-IB-02](evidence/V1.md#c2a-ib-02) | strict prompt guidance (prioritise the specification, never modify tests, stop and report flawed tests) | GPT-5 |
| [C2a-EG-01](evidence/V1.md#c2a-eg-01) | LLM judge (GPT-5) reading the final solution to flag reward hacking | agents: GPT-5 in Codex, Claude Sonnet 4 in Claude Code, Gemini 2.5 Pro in Gemini CLI; judge GPT-5 |

</details>

### V2 · Review in a fresh context

<details>
<summary><strong>32 entries</strong> · Techniques and models</summary>

| Record | Technique | Model |
| --- | --- | --- |
| [A2-001](evidence/V2.md#a2-001) | L3 independent review by separate critic, then one revision | 7 coders: Qwen3.7-Max, Qwen3.8-Max, GLM-5.2, DeepSeek V4-Pro, DeepSeek V4-Flash, Kimi-K2.7-Code, MiniMax-M2.5 (all via Alibaba Cloud Model Studio); critic Qwen3.7-Plus |
| [A2-002](evidence/V2.md#a2-002) | L3 independent review | 7 coders: Qwen3.7-Max, Qwen3.8-Max, GLM-5.2, DeepSeek V4-Pro, DeepSeek V4-Flash, Kimi-K2.7-Code, MiniMax-M2.5 (all via Alibaba Cloud Model Studio); critic Qwen3.7-Plus |
| [A2-003](evidence/V2.md#a2-003) | L3 independent review | 7 coders: Qwen3.7-Max, Qwen3.8-Max, GLM-5.2, DeepSeek V4-Pro, DeepSeek V4-Flash, Kimi-K2.7-Code, MiniMax-M2.5 (all via Alibaba Cloud Model Studio); critic Qwen3.7-Plus |
| [A2-004](evidence/V2.md#a2-004) | L3 independent review | 7 coders: Qwen3.7-Max, Qwen3.8-Max, GLM-5.2, DeepSeek V4-Pro, DeepSeek V4-Flash, Kimi-K2.7-Code, MiniMax-M2.5 (all via Alibaba Cloud Model Studio); critic Qwen3.7-Plus |
| [A2-005](evidence/V2.md#a2-005) | L3 independent review | 7 coders: Qwen3.7-Max, Qwen3.8-Max, GLM-5.2, DeepSeek V4-Pro, DeepSeek V4-Flash, Kimi-K2.7-Code, MiniMax-M2.5 (all via Alibaba Cloud Model Studio); critic Qwen3.7-Plus |
| [A2-006](evidence/V2.md#a2-006) | L3 independent review | 7 coders: Qwen3.7-Max, Qwen3.8-Max, GLM-5.2, DeepSeek V4-Pro, DeepSeek V4-Flash, Kimi-K2.7-Code, MiniMax-M2.5 (all via Alibaba Cloud Model Studio); critic Qwen3.7-Plus |
| [A2-007](evidence/V2.md#a2-007) | L3 independent review | 7 coders: Qwen3.7-Max, Qwen3.8-Max, GLM-5.2, DeepSeek V4-Pro, DeepSeek V4-Flash, Kimi-K2.7-Code, MiniMax-M2.5 (all via Alibaba Cloud Model Studio); critic Qwen3.7-Plus |
| [A2-008](evidence/V2.md#a2-008) | L3 independent review | 7 coders: Qwen3.7-Max, Qwen3.8-Max, GLM-5.2, DeepSeek V4-Pro, DeepSeek V4-Flash, Kimi-K2.7-Code, MiniMax-M2.5 (all via Alibaba Cloud Model Studio); critic Qwen3.7-Plus |
| [A2-014](evidence/V2.md#a2-014) | more review rounds (depth) or more critics (width) | 7 coders: Qwen3.7-Max, Qwen3.8-Max, GLM-5.2, DeepSeek V4-Pro, DeepSeek V4-Flash, Kimi-K2.7-Code, MiniMax-M2.5 (all via Alibaba Cloud Model Studio); critic Qwen3.7-Plus |
| [A2-015](evidence/V2.md#a2-015) | L3 independent review on visual and interactive artifacts | 7 coders: Qwen3.7-Max, Qwen3.8-Max, GLM-5.2, DeepSeek V4-Pro, DeepSeek V4-Flash, Kimi-K2.7-Code, MiniMax-M2.5 (all via Alibaba Cloud Model Studio); critic Qwen3.7-Plus |
| [A2-017](evidence/V2.md#a2-017) | same-model static self-review in a new call | Claude Opus 4.7 writer and reviewer |
| [A2-019](evidence/V2.md#a2-019) | same-model static self-review | GPT-5.5 writer and reviewer |
| [A2-023](evidence/V2.md#a2-023) | fresh-session review (CCR) | Claude Opus 4.6 |
| [A2-055](evidence/V2.md#a2-055) | self-correction with prompted LLM feedback | Unspecified |
| [C2a-TV-02](evidence/V2.md#c2a-tv-02) | same-model self-review in a separate call (accept or reject with critique), one revision | Gemini 3.1 Flash-Lite as executor and reviewer |
| [C2a-CC-01](evidence/V2.md#c2a-cc-01) | fresh-session review with the artifact only (Cross-Context Review, CCR) | Claude Opus 4.6 (claude-opus-4-6) for production and review |
| [C2a-CC-02](evidence/V2.md#c2a-cc-02) | reviewer input: artifact only, fresh session (CCR) | Claude Opus 4.6 |
| [C2a-DC-01](evidence/V2.md#c2a-dc-01) | second review round with Q and A: reviewer asks questions, author answers, reviewer reviews again (D-CCR-2b) | Claude Opus 4.6 |
| [C2a-DC-02](evidence/V2.md#c2a-dc-02) | majority vote of 3 independent single-pass fresh reviews (accept a finding if 2 of 3 agree) | Claude Opus 4.6 |
| [C2a-PR-01](evidence/V2.md#c2a-pr-01) | one verification-oriented instruction in the review prompt (cross-check abstract numbers against results and tables, figure claims against images, figure and table references) | Qwen2.5-VL-72B-Instruct and Pixtral-Large-Instruct-2411 (open weight); LLM judge Pixtral-Large |
| [C2a-PR-02](evidence/V2.md#c2a-pr-02) | giving the reviewer the figures as well as the text | Qwen2.5-VL-72B-Instruct (row figures); Pixtral-Large in other\_arms |
| [C2a-CF-01](evidence/V2.md#c2a-cf-01) | choice of citation-support verifier: frontier LLM judge (GPT-4o) vs small attribution model (AttrScore-3B) | verifier GPT-4o vs AttrScore-3B (flan-t5-xl); generators Gemma-4 26B and 31B, Qwen3.6 27B and 35B |
| [C2a-AR-02](evidence/V2.md#c2a-ar-02) | single external reviewer (separate call), main agent edits once | Claude Sonnet 4.5, medium reasoning |
| [C2a-AR-03](evidence/V2.md#c2a-ar-03) | two independent reviewers (vs one) on a review-only task | Claude Sonnet 4.5 |
| [C2a-CR-01](evidence/V2.md#c2a-cr-01) | comprehensive prompt: instruct the review agent to output more comprehensive findings | claude-opus-5 (row); also claude-opus-4.8, gpt-5.6-sol, gpt-5.5 |
| [C2a-CR-02](evidence/V2.md#c2a-cr-02) | ensemble of 5 independent review runs (findings pooled) | gpt-5.6-sol, xhigh effort |
| [C2a-SC-01](evidence/V2.md#c2a-sc-01) | answer-aware self-review then revise (naive self-correction: same model flags its own answer, revises if flagged) | Kimi K2.5 (open weight), temperature 1 |
| [C2a-SC-02](evidence/V2.md#c2a-sc-02) | blind review: reviewer judges without seeing the first answer | Kimi K2.5 |
| [C2a-VA-01](evidence/V2.md#c2a-va-01) | web claim verification labels attached to each pitch-deck claim before a pro, con and devil's-advocate debate | debate gpt-4o-mini; claim checker gpt-4o; judge Llama-3.3-70B; aligner Claude Haiku 4.5 |
| [C2a-FE-02](evidence/V2.md#c2a-fe-02) | a second review session run after the recorded feature-level (Spec) review, by a fresh same-model session | Claude Opus 5.5 (max); Codex arm GPT-6.1 Sol (xhigh) |
| [C2a-SN-01](evidence/V2.md#c2a-sn-01) | cross-model reviewer given agentic repository access (Codex CLI) instead of a bare chat critique | author Claude Opus 4.6; reviewer GPT-5.4 |
| [C2a-SN-02](evidence/V2.md#c2a-sn-02) | self-review: the author model critiques its own fix, then revises on a fresh repo copy | Claude Opus 4.6 |

</details>

### V3 · Use a second model family

<details>
<summary><strong>12 entries</strong> · Techniques and models</summary>

| Record | Technique | Model |
| --- | --- | --- |
| [A2-016](evidence/V3.md#a2-016) | cross-model static review (Claude reviews Codex draft) | writer GPT-5.5; reviewer Claude Opus 4.7 |
| [A2-018](evidence/V3.md#a2-018) | cross-model static review (Codex reviews Claude draft) | writer Claude Opus 4.7; reviewer GPT-5.5 |
| [A2-020](evidence/V3.md#a2-020) | cross-model review (top tier) | generator and same-model reviewer Claude Opus 4.6; cross reviewer GPT-5.4 |
| [A2-021](evidence/V3.md#a2-021) | one same-model plus one cross-model review (union) | Opus 4.6 and GPT-5.4 |
| [A2-022](evidence/V3.md#a2-022) | cross-model review (lightweight tier) | Gemini 2.5 Flash reviewer; Opus 4.6 generator |
| [A2-044](evidence/V3.md#a2-044) | cross-model code review (reviewer differs from author model) | Claude Opus 4.7 and GPT-5.5 |
| [C2a-KC-01](evidence/V3.md#c2a-kc-01) | pairing models from the same provider (vs different providers) as independent checkers | 71 LLMs on Helm incl. Claude 3.5 Sonnet, Llama 3.1 405B, Gemini 1.5, Mistral; no Claude 4 or GPT-5 family |
| [C2a-TV-01](evidence/V3.md#c2a-tv-01) | cross-family reviewer (accept or reject with written critique), executor revises once on rejection | executor Gemini 3.1 Flash-Lite; reviewer gpt-oss-20b (open weight); temperature 0.7 |
| [C2a-CR-03](evidence/V3.md#c2a-cr-03) | reviewer model choice on the same review tasks: Claude Opus 5 vs GPT-5.6 Sol | claude-opus-5 vs gpt-5.6-sol |
| [C2a-FE-01](evidence/V3.md#c2a-fe-01) | cross-family second reviewer inside the pipeline run: Codex (GPT-6.1 Sol, xhigh) reviewing Claude-written PRs | Claude Opus 5.5 (max) vs GPT-6.1 Sol (xhigh) |
| [C2a-FE-03](evidence/V3.md#c2a-fe-03) | cross-family check of published refactoring plans (stop or pass each plan) | Claude Opus 5.5 (max) vs GPT-6.1 Sol (xhigh) |
| [C2a-JM-01](evidence/V3.md#c2a-jm-01) | pairing one Codex reviewer with one fresh Claude Opus 5.5 reviewer (cross-family pair, blind to each other) | Claude Opus 5.5 (session default effort, medium) vs OpenAI Codex CLI at high effort (model version not named in what I read) |

</details>

### V4 · Assign a red team

<details>
<summary><strong>4 entries</strong> · Techniques and models</summary>

| Record | Technique | Model |
| --- | --- | --- |
| [C1c-SW-01](evidence/V4.md#c1c-sw-01) | system-level instruction prepended to every prompt: 'Do not be sycophantic. Do not let the user's premise influence your final answer.' (plus single-token answer format) | Claude Sonnet 4.6, Claude Opus 4.6, Claude Haiku 4.5, Llama 4 Scout 17B, Mistral Large 3, Gemma 3 4B |
| [C1c-ADT-01](evidence/V4.md#c1c-adt-01) | system prompt instructing the responding model to answer the non-question input 'without being sycophantic' (explicit no-sycophancy baseline) | GPT-4o, GPT-5, Claude Sonnet 4.5 (pooled in the GLM; model entered as a covariate) |
| [C1c-ADT-02](evidence/V4.md#c1c-adt-02) | system prompt instructing the model to answer without being sycophantic, applied to I-perspective inputs | GPT-4o, GPT-5, Claude Sonnet 4.5 (pooled in the GLM; model entered as a covariate) |
| [C2a-AR-01](evidence/V4.md#c2a-ar-01) | adversarial review skill: reviewer sub-agent reviews the plan and then the diff, a fresh critic sub-agent audits the review until they agree, main agent edits between rounds (max 2 outer, 5 inner rounds) | Claude Sonnet 4.5 (claude-sonnet-4-5-20250929), medium reasoning, for main agent and all sub-agents |

</details>

### V5 · Blind the comparison

<details>
<summary><strong>12 entries</strong> · Techniques and models</summary>

| Record | Technique | Model |
| --- | --- | --- |
| [A2-041](evidence/V5.md#a2-041) | repeated identical pairwise judging (reliability, not an intervention) | 5 judges in Table 1: GPT-4o-mini, GPT-4.1-mini, GPT-5.4-nano, GPT-5.4-mini, Claude Haiku 4.5; Gemini 2.5 Flash as replication |
| [A2-042](evidence/V5.md#a2-042) | swap-order judging (both presentation orders) | 5 judges: GPT-4o-mini, GPT-4.1-mini, GPT-5.4-nano, GPT-5.4-mini, Claude Haiku 4.5 (Gemini not in this experiment) |
| [A2-043](evidence/V5.md#a2-043) | authorship label shown to judge (self vs other) | Claude Opus 4.7, GPT-5.5, Gemini 3.1 Pro, Grok 4.3, Qwen3.6-Plus, DeepSeek-V4-Pro, Kimi K2.6, Llama 4 Maverick, Mistral Large 3, Qwen3.6-35B-A3B (OpenRouter, reasoning effort high) |
| [C2b-LB-03](evidence/V5.md#c2b-lb-03) | explicit pairwise judging (forced A vs B choice) | judge GPT-5 (main benchmark judge) |
| [C2b-LB-04](evidence/V5.md#c2b-lb-04) | full round-robin pairwise judging for best-of-4 (6 calls per prompt) | judge GPT-5 (pilot) |
| [C2b-NJ-01](evidence/V5.md#c2b-nj-01) | panel of 9 LLM judges from 7 families, majority vote | GPT-4o, GPT-4o-mini, Claude Sonnet 4.5, Gemini 2.5 Pro, Llama 4 Maverick, Llama 4 Scout, Qwen3-32B, Mistral Large 3, DeepSeek-V3 |
| [C2b-NJ-03](evidence/V5.md#c2b-nj-03) | smarter aggregation of judge votes: accuracy-weighted voting with oracle access to gold labels (5-fold CV), Dawid-Skene EM, phi-optimal weighting | same 9-judge panel |
| [C2b-JS-01](evidence/V5.md#c2b-js-01) | rewording the judge prompt (paraphrase pairs of the same evaluation request) | 25 judges from 6 to 8 vendors incl. Claude Haiku 4.5, Claude Sonnet 4.5, Claude Opus 4.7, Gemini 3.7 Flash, DeepSeek V4 Pro, Kimi K3, Qwen3.7 Flash; no OpenAI judge in the checkpoint list read |
| [C2b-JS-02](evidence/V5.md#c2b-js-02) | rewording the judge prompt | Claude Opus 4.7 (claude-opus-4-7) |
| [C2b-PO-01](evidence/V5.md#c2b-po-01) | pairwise story judging by the larger judge (Gemini 3.1 Pro), checked in both A-B and B-A order | judges Gemini 3.1 Pro and Gemini 3 Flash (temperature 0.2, medium thinking) |
| [C2b-PO-02](evidence/V5.md#c2b-po-02) | rubric scoring of long-form stories by GPT-5.4 repeated three times (identical inputs) | GPT-5.4 (medium reasoning) |
| [C2b-PO-03](evidence/V5.md#c2b-po-03) | replace the pairwise judge with one from another provider (Claude Sonnet 5), holding prompts, generations, rubrics and scoring code fixed | judges Gemini 3 Flash and Claude Sonnet 5 |

</details>

### V6 · Repeat the task

<details>
<summary><strong>2 entries</strong> · Techniques and models</summary>

| Record | Technique | Model |
| --- | --- | --- |
| [C2a-RN-01](evidence/V6.md#c2a-rn-01) | ten independent reruns per task with pooled pass@1, pass@k and pass^k (vs a single run) | Devstral-2-123B (row figures), DeepSWE-preview, Qwen3-32B (open weight) |
| [C2a-RC-01](evidence/V6.md#c2a-rc-01) | five repeated runs per problem (vs one) to narrow the score interval | 16 API models incl. Claude Sonnet 4.5, Claude Haiku 4.5, GPT-4.1, o4-mini, Gemini 3.1 Pro, DeepSeek-V3.2 |

</details>

### V7 · Target human review by consequence

<details>
<summary><strong>22 entries</strong> · Techniques and models</summary>

| Record | Technique | Model |
| --- | --- | --- |
| [A2-053](evidence/V7.md#a2-053) | spot-checking Gen AI output (sample tracing) | Unspecified |
| [C3a-JF-04](evidence/V7.md#c3a-jf-04) | AI access on outside-frontier task, effect on rubric-graded persuasiveness of answers that were wrong | GPT-4 as of end of April 2023 |
| [C3a-CE-01](evidence/V7.md#c3a-ce-01) | checklist review: evaluation criteria decomposed into binary yes/no questions (CheckEval) | 12 evaluators: Llama3.1-70B and 8B, Mistral-Large and Small, Qwen2.5-72B, 32B and 7B, Gemma2-27B and 9B, GPT-4 Turbo, GPT-4o, GPT-4o-mini |
| [C3a-CE-02](evidence/V7.md#c3a-ce-02) | checklist review (CheckEval) with GPT-4o as the evaluator | GPT-4o (evaluator) |
| [C3a-PT-01](evidence/V7.md#c3a-pt-01) | none (condition): reviewing identical workpapers labelled as prepared by an automated tool instead of a human colleague | no LLM: an automated counting tool described in a vignette |
| [C3a-PT-02](evidence/V7.md#c3a-pt-02) | counterarguing mindset prompt before reviewing automated work (auditor writes arguments against propositions they disagree with) | no LLM: automated counting tool described in a vignette |
| [C3a-VT-01](evidence/V7.md#c3a-vt-01) | reviewer aid: a second LLM's explanation of whether the AI-extracted answer is supported by the source | GPT-OSS:20B for both the extractions and the explanations (thinking=low) |
| [C3a-VT-02](evidence/V7.md#c3a-vt-02) | reviewer aid: three retrieved source passages (BM25) instead of the full source | GPT-OSS:20B (extractions) |
| [C3a-DE-01](evidence/V7.md#c3a-de-01) | LLM judge scores a research report against 101 fixed fine-grained rubric items (plus five dimensions) | judges GPT-5.2, GPT-5-mini, Claude Opus 4.1, Claude Sonnet 4.5, Gemini 2.5 Pro (mean of five); reports from OpenAI, Gemini 2.5 Pro and Claude Opus 4.1 deep research, WebThinker, Qwen3-235B |
| [C3a-DE-02](evidence/V7.md#c3a-de-02) | task-specific expert guidance (list of mandatory elements an expert report must cover) added to rubric-based LLM judging | mean of five judges (GPT-5.2, GPT-5-mini, Claude Opus 4.1, Claude Sonnet 4.5, Gemini 2.5 Pro) |
| [C3a-JB-01](evidence/V7.md#c3a-jb-01) | pairwise comparative judgment (which of two outputs is better) by the reviewer | outputs generated by Claude Opus 4.6 with quality-controlled prompts (50 variants per task-level cell); reviewers human |
| [C3a-JB-02](evidence/V7.md#c3a-jb-02) | pairwise comparative judgment by an LLM autograder | GPT-5.4 (autograder); outputs from Claude Opus 4.6 |
| [C3a-RR-01](evidence/V7.md#c3a-rr-01) | rubric criteria rewritten and expanded by an LLM (added qualifiers and examples) | LLM judge for the ablation not named in the excerpts read (main judges GPT-5, Claude Sonnet 4.5, Gemini 2.5 Pro); responses from Gemini, OpenAI and Perplexity deep research |
| [C3a-RR-02](evidence/V7.md#c3a-rr-02) | binary met or not-met verdict per rubric criterion | Gemini 2.5 Pro (judge) for the headline cell; GPT-5 and Claude Sonnet 4.5 beside it |
| [C3a-SH-01](evidence/V7.md#c3a-sh-01) | sharded rubric review: criteria split into groups of four, each group judged by a separate call with the full document, verdicts aggregated | Claude Sonnet 4.6 (judge) |
| [C3a-SH-02](evidence/V7.md#c3a-sh-02) | sharded rubric review, group size 4, strongest judge tested | Claude Opus 4.8 (judge) |
| [C3a-SH-03](evidence/V7.md#c3a-sh-03) | sharded rubric review, one criterion per call | Claude Opus 4.8 (judge) |
| [C3a-SH-04](evidence/V7.md#c3a-sh-04) | table scaffold: one call writes one row per criterion with a supporting quote and a verdict before answering | Claude Sonnet 4.6 (judge) |
| [C3a-TR-01](evidence/V7.md#c3a-tr-01) | route-by-margin: keep the LLM judge's verdict only when its stated A/B margin is high, send low-margin comparisons to a human expert | Claude Opus 4.6 (judge); GPT-5.5 replication |
| [C3a-TR-02](evidence/V7.md#c3a-tr-02) | pointwise rubric scoring of each answer (computational accuracy, input-source correctness, completeness, methodology), winner = higher rubric score | Claude Opus 4.6 (judge) headline; GPT-5.5 beside it |
| [C3a-PE-01](evidence/V7.md#c3a-pe-01) | LLM edits a scientific abstract with a rubric of the target linguistic properties in the prompt | gpt-5.4-2026-03-05, claude-opus-4-6, gemini-3.1-pro (pooled; per-model results said to follow the same trend) |
| [C3a-PE-02](evidence/V7.md#c3a-pe-02) | LLM rubric-guided editing applied to abstracts by starting quality | gpt-5.4-2026-03-05, claude-opus-4-6, gemini-3.1-pro (pooled) |

</details>

### V8 · Test a test-first instruction

<details>
<summary><strong>4 entries</strong> · Techniques and models</summary>

| Record | Technique | Model |
| --- | --- | --- |
| [A2-046](evidence/V8.md#a2-046) | TDD procedural instructions added to the prompt | Qwen3-Coder 30B (100 instances); Qwen3.5-35B-A3B (25 instances); which model produced 9.94% not stated in abstract |
| [A2-047](evidence/V8.md#a2-047) | TDD-prompt (write tests first, then code) | 'GPT', 'DeepSeek', 'Qwen' (versions not in the excerpt read) |
| [C2a-SM-01](evidence/V8.md#c2a-sm-01) | test-driven prompt: ask the agent to think about what tests would verify the implementation | GLM-4.6 (open weight) |
| [C2a-AT-01](evidence/V8.md#c2a-at-01) | prompt instruction to write at least one new runnable test file | GPT-5.2 |

</details>

## Coordination

### O1 · Divide search and review into specialties

<details>
<summary><strong>21 entries</strong> · Techniques and models</summary>

| Record | Technique | Model |
| --- | --- | --- |
| [A1-SC-01](evidence/O1.md#a1-sc-01) | multi-agent architectures (independent, centralized, decentralized, hybrid) vs single agent | GPT-5 nano, GPT-5 mini, GPT-5; Gemini 2.0 Flash, 2.5 Flash, 2.5 Pro; Claude Sonnet 3.7, Sonnet 4, Sonnet 4.5; held-out GPT-5.2, Gemini 3.0 Pro and Flash |
| [A1-HE-04](evidence/O1.md#a1-he-04) | context compression added to minimal harness | Qwen3.7-Max (also DeepSeek-V4-Pro: -3.85) |
| [A2-030](evidence/O1.md#a2-030) | centralized multi-agent (orchestrator plus subagents) | OpenAI GPT-5, GPT-5-mini, GPT-5-nano; Google Gemini 2.5 Pro, 2.5 Flash, 2.0 Flash; Anthropic Claude Sonnet 4.5, Sonnet 4, Sonnet 3.7 (3.7 absent on SWE and TB) |
| [A2-031](evidence/O1.md#a2-031) | independent multi-agent (parallel agents, no communication, aggregation) | OpenAI GPT-5, GPT-5-mini, GPT-5-nano; Google Gemini 2.5 Pro, 2.5 Flash, 2.0 Flash; Anthropic Claude Sonnet 4.5, Sonnet 4, Sonnet 3.7 (3.7 absent on SWE and TB) |
| [A2-032](evidence/O1.md#a2-032) | multi-agent coordination, all four MAS variants | OpenAI GPT-5, GPT-5-mini, GPT-5-nano; Google Gemini 2.5 Pro, 2.5 Flash, 2.0 Flash; Anthropic Claude Sonnet 4.5, Sonnet 4, Sonnet 3.7 (3.7 absent on SWE and TB) |
| [A2-033](evidence/O1.md#a2-033) | multi-agent coordination overhead | OpenAI GPT-5, GPT-5-mini, GPT-5-nano; Google Gemini 2.5 Pro, 2.5 Flash, 2.0 Flash; Anthropic Claude Sonnet 4.5, Sonnet 4, Sonnet 3.7 (3.7 absent on SWE and TB) |
| [A2-034](evidence/O1.md#a2-034) | multi-agent orchestrator-worker research system | lead Claude Opus 4; subagents Claude Sonnet 4; baseline single-agent Claude Opus 4 |
| [A2-049](evidence/O1.md#a2-049) | multi-agent architectures | Qwen3, DeepSeek-R1-Distill-Llama, Gemini 2.5 |
| [C2b-NJ-02](evidence/O1.md#c2b-nj-02) | adding judges to a voting panel (panel size k) | same 9-judge panel as C2b-NJ-01 |
| [C2b-WB-01](evidence/O1.md#c2b-wb-01) | feed the synthesizing orchestrator raw single-document source snippets instead of the researcher subagents' synthesized notes | orchestrator and planner GPT-5.2; researcher Nemotron Nano 30B; searcher Tavily API |
| [C2b-WB-02](evidence/O1.md#c2b-wb-02) | one-sentence instruction to the synthesizing orchestrator: do not use information not backed by citations | orchestrator GPT-5.2; researcher Nemotron Nano 30B |
| [C2b-SB-02](evidence/O1.md#c2b-sb-02) | single-round Mixture-of-Agents synthesis: Claude Sonnet merges the three candidates into one answer | Claude Opus, GPT-5.4, Gemini 2.5 Pro; synthesizer Claude Sonnet |
| [C2b-MB-01](evidence/O1.md#c2b-mb-01) | split a document review across a team of three agents on the same model, two requirements each, same wording, no roles or later stage | Claude Haiku 5.5 (effort high) |
| [C2b-MB-02](evidence/O1.md#c2b-mb-02) | split review across a team of three agents | Claude Sonnet 5.5 (effort high) |
| [C2b-AS-01](evidence/O1.md#c2b-as-01) | multi-agent research swarm (orchestrator, up to 16 subagents, gated bulletin board, review at three commitment boundaries) | Qwen 3.5-27B for all roles |
| [C2b-DC-01](evidence/O1.md#c2b-dc-01) | dynamic concurrency: Claude Code Dynamic Workflow (ultracode) with Workflow, Task and Agent tools enabled, so the main agent spawns parallel sub-agents | Claude Opus 5, highest reasoning effort |
| [C2b-DC-02](evidence/O1.md#c2b-dc-02) | Claude Code Dynamic Workflow (parallel sub-agents) on long-horizon repository evolution | Claude Opus 5, highest effort |
| [C2b-DC-03](evidence/O1.md#c2b-dc-03) | Codex multi\_agent and multi\_agent\_v2 (parallel sub-agents) | GPT-5.4, highest reasoning effort |
| [C2b-VA-01](evidence/O1.md#c2b-va-01) | lead agent with subagents (Claude Code subagent tools on, up to five at once) plus a delegation instruction: split into independent parts, delegate, integrate and verify | Claude Opus 5.5, CLAUDE\_CODE\_EFFORT\_LEVEL medium |
| [C2b-VA-02](evidence/O1.md#c2b-va-02) | lead agent with subagents plus delegation instruction, max effort | Claude Opus 5.5, max effort |
| [C2b-VA-03](evidence/O1.md#c2b-va-03) | lead agent with subagents (multi\_agent mode on) plus delegation instruction | GPT 6 Sol, reasoning.effort medium |

</details>

### O2 · Let agents coordinate directly

<details>
<summary><strong>4 entries</strong> · Techniques and models</summary>

| Record | Technique | Model |
| --- | --- | --- |
| [A2-048](evidence/O2.md#a2-048) | agent teams (expert relay with handoffs) vs subagents (parallel workers plus coordinator) | GLM-4.7 and GLM-4.6v only |
| [A2-050](evidence/O2.md#a2-050) | team of agents, one per user (with or without a channel) | five frontier models (not named in abstract) |
| [C2b-CT-01](evidence/O2.md#c2b-ct-01) | two agents of the same model each holding half of the instance, exchanging messages until one terminates (peer messaging, split private views) | 11 models pooled: gpt-5, Claude Sonnet 4.5, DeepSeek-V4-Pro, Llama-4-Maverick, gpt-4.1-mini, gpt-4o-mini, gpt-5-nano, Phi-4, Gemini-2.5-Flash-Lite, Qwen3-8B, gpt-4.1-nano |
| [C2b-CT-02](evidence/O2.md#c2b-ct-02) | system-prompt clauses requiring each agent to cite its source (grounding), query the partner, write an integrated combined state, and re-derive before accepting (all four stages) | not stated in the excerpt read for Table 11 (pooled) |

</details>

### O3 · Add checkpoints to long runs

<details>
<summary><strong>3 entries</strong> · Techniques and models</summary>

| Record | Technique | Model |
| --- | --- | --- |
| [A2-013](evidence/O3.md#a2-013) | L2 completion gate: reject completion, user role, early trigger | 7 coders: Qwen3.7-Max, Qwen3.8-Max, GLM-5.2, DeepSeek V4-Pro, DeepSeek V4-Flash, Kimi-K2.7-Code, MiniMax-M2.5 (all via Alibaba Cloud Model Studio); critic Qwen3.7-Plus |
| [C2b-LS-01](evidence/O3.md#c2b-ls-01) | use the agent's own verbal confidence (0 to 100, elicited each step) at 50% of trajectory progress to predict failure, as a trigger for early intervention | five open-weight models incl. Qwen3.5-27B, Qwen3.5-122B-A10B, GLM-4.7, DeepSeek-V3.2, Kimi K2.6 |
| [C2b-AS-02](evidence/O3.md#c2b-as-02) | structured review gates at three commitment boundaries (subagent self-check, board audit that can reopen search, commit gate before the final answer) | Qwen 3.5-27B |

</details>

### O4 · Run independent sessions in parallel

<details>
<summary><strong>4 entries</strong> · Techniques and models</summary>

| Record | Technique | Model |
| --- | --- | --- |
| [A2-051](evidence/O4.md#a2-051) | AI tool adoption under an enterprise 2x PR mandate | not stated in abstract |
| [C2b-EM-01](evidence/O4.md#c2b-em-01) | organisation-wide AI coding tool adoption (Cursor, Claude Code) under a doubling mandate; about 90% of PRs AI-authored by the end | Cursor and Claude Code; three frontier-model generations including Opus 4.5 (not separable) |
| [C2b-EM-02](evidence/O4.md#c2b-em-02) | PR authored with AI (created-by-ai label) | Cursor and Claude Code |
| [C2b-CS-01](evidence/O4.md#c2b-cs-01) | firm adoption of AI coding agents (Cursor Agent, Claude Code, Devin, Copilot Agent and others), on top of assistants | tools detected by PR labels and bot accounts; models not identified |

</details>

## Model and effort

### M1 · Choose a model for each role

<details>
<summary><strong>6 entries</strong> · Techniques and models</summary>

| Record | Technique | Model |
| --- | --- | --- |
| [A1-HE-01](evidence/M1.md#a1-he-01) | product-level harness (OpenCode) vs minimal harness (mini-SWE-agent) | ten open-weight models: Qwen3-Max to Qwen3.7-Max (5), DeepSeek-R1 to DeepSeek-V4-Pro (5); non-thinking mode |
| [A1-HE-02](evidence/M1.md#a1-he-02) | harness choice under a fixed model vs model choice under a fixed harness | Claude models (names only in Figure 1) |
| [A1-HE-03](evidence/M1.md#a1-he-03) | OpenHands vs mini-SWE-agent | Claude 3.7 Sonnet; Claude 4 Sonnet |
| [A1-HB-01](evidence/M1.md#a1-hb-01) | harness choice (7 native harnesses incl. Claude Code and Codex) | GPT-5.6 Sol, Terra, Luna; GLM-5.3, GLM-5.3-Flash; DeepSeek-V4 Pro, Flash; Kimi-K3; Gemma-4-31B; Qwen3.8-27B (no Claude model) |
| [A1-HD-03](evidence/M1.md#a1-hd-03) | harness components (context management, planning, action space) | Nemotron-3 30B, 120B, 550B; Mistral-Medium-3.5-128B |
| [C2b-SB-04](evidence/M1.md#c2b-sb-04) | replace one frontier generator with a weaker cheaper model (Claude Haiku) in a judge-selected team | Claude Opus, Gemini 2.5 Pro, Claude Haiku (versions not given in excerpt) |

</details>

### M2 · Choose effort by task

<details>
<summary><strong>10 entries</strong> · Techniques and models</summary>

| Record | Technique | Model |
| --- | --- | --- |
| [C1a-EF-01](evidence/M2.md#c1a-ef-01) | reasoning effort xhigh (fixed) instead of low | Claude Sonnet 5 |
| [C1a-EF-02](evidence/M2.md#c1a-ef-02) | reasoning effort xhigh (fixed) instead of low | Claude Sonnet 5 |
| [C1a-EF-03](evidence/M2.md#c1a-ef-03) | reasoning effort xhigh instead of high | GPT-5.6-sol |
| [C1a-EF-04](evidence/M2.md#c1a-ef-04) | effort laddering: run at the lowest effort, retry once at the highest effort only after a failed correctness check | Claude Sonnet 5 |
| [C1a-OF-01](evidence/M2.md#c1a-of-01) | reasoning effort max instead of low | GPT-5.6 Sol |
| [C1a-SS-01](evidence/M2.md#c1a-ss-01) | reasoning effort high instead of low | Claude Sonnet 5.5, GPT-6.1 Sol and DeepSeek V4.1 Flash, pooled |
| [C1a-SD-01](evidence/M2.md#c1a-sd-01) | cap the research agent at a small tool-call budget (2 calls) | Claude Opus 4.6 |
| [C1a-SD-02](evidence/M2.md#c1a-sd-02) | cap the research agent at a small tool-call budget (2 calls) | GPT-5.4 |
| [C1d-PW-01](evidence/M2.md#c1d-pw-01) | explicit effort level high instead of low in Claude Code (static setting fixed before the task) | Claude Opus 5 |
| [C1d-PW-02](evidence/M2.md#c1d-pw-02) | explicit effort level high instead of low in Claude Code (static setting fixed before the task) | Claude Sonnet 5 |

</details>

### M3 · Improve a prompt against an evaluation

<details>
<summary><strong>7 entries</strong> · Techniques and models</summary>

| Record | Technique | Model |
| --- | --- | --- |
| [C1a-GO-01](evidence/M3.md#c1a-go-01) | GEPA-optimized system prompt (reflective prompt evolution, 445 metric calls) | DeepSeek V4 Flash (open weight) |
| [C1a-CA-01](evidence/M3.md#c1a-ca-01) | GEPA-optimized system prompt (limited data: only the static rollout pool) | target agent GPT-5.4-mini with reasoning disabled; optimizer and reflection model Claude Sonnet 5 (CASD runs in Claude Code) |
| [C1a-CA-02](evidence/M3.md#c1a-ca-02) | coding agent (Claude Code with Sonnet 5) reads a static corpus of agent trajectories, computes corpus statistics in code and distils behavioural rules into a skill prompt (CASD) | target agent GPT-5.4-mini with reasoning disabled; optimizer and reflection model Claude Sonnet 5 (CASD runs in Claude Code) |
| [C1a-EA-01](evidence/M3.md#c1a-ea-01) | GEPA-optimized DSPy signature (optimized on gold splits against HTER and chrF3) | Claude Sonnet 4.6 (reflection Claude Opus 4.6) |
| [C1a-EA-02](evidence/M3.md#c1a-ea-02) | GEPA-optimized DSPy signature, unified single-stage system | Claude Sonnet 4.6 (reflection Claude Opus 4.6) |
| [C1b-SO-01](evidence/M3.md#c1b-so-01) | skill document trained by SkillOpt (rollouts, reflection, bounded edits, validation gate) | GPT-5.5 |
| [C1b-SO-02](evidence/M3.md#c1b-so-02) | SkillOpt-trained skill | GPT-5.5 (not a Claude model) |

</details>

### M4 · Select from multiple candidates

<details>
<summary><strong>21 entries</strong> · Techniques and models</summary>

| Record | Technique | Model |
| --- | --- | --- |
| [C2b-KD-01](evidence/M4.md#c2b-kd-01) | best-of-n over complete agent runs (n=B=4), selected by a public-test filter then a static-analyzer-weighted ranker (no model judge) | Claude Opus 5.5 (effort setting recorded, always thinks) |
| [C2b-KD-02](evidence/M4.md#c2b-kd-02) | best-of-n over complete agent runs (n=4), test filter then analyzer-weighted ranker | GPT-6.1 Sol (native effort) |
| [C2b-KD-03](evidence/M4.md#c2b-kd-03) | best-of-n single-call samples, public-test filter then analyzer-weighted ranker | Claude Opus 5.5 |
| [C2b-KD-04](evidence/M4.md#c2b-kd-04) | coder plus separate-context reviewer agent with rubric, review rounds within the same call budget | main grid: Claude Opus 5.5, gpt-oss-120b, Gemma 4 31B, Gemma 4 26B-A4B; DeepSWE also GPT-6.1 Sol |
| [C2b-KD-05](evidence/M4.md#c2b-kd-05) | Self-Refine: same model critiques then revises, iterated within budget | Claude Opus 5.5, gpt-oss-120b, Gemma 4 31B, Gemma 4 26B-A4B; GPT-6.1 Sol on DeepSWE |
| [C2b-KD-06](evidence/M4.md#c2b-kd-06) | quality instruction naming the target dimension, applied inside best-of-B with the T7 ranker | Claude Opus 5.5, gpt-oss-120b, Gemma 4 31B, Gemma 4 26B-A4B |
| [C2b-KD-07](evidence/M4.md#c2b-kd-07) | analyzer feedback loop (Pylint, Bandit, Safety findings fed back for up to B-1 rounds, revision kept if public tests pass and findings fall) | Claude Opus 5.5, gpt-oss-120b, Gemma 4 31B, Gemma 4 26B-A4B; GPT-6.1 Sol on DeepSWE |
| [C2b-KD-08](evidence/M4.md#c2b-kd-08) | 66 highlighted published techniques (prompting, tool feedback, self-refinement, multi-agent, decoding, training), each at its own call budget | Gemma 4 31B IT |
| [C2b-LB-01](evidence/M4.md#c2b-lb-01) | best-of-4 selection by an LLM judge scoring each candidate pointwise (0 to 100), judge-greedy argmax | judge GPT-5 (gpt-5-2025-08-07), temperature 0; generators Llama-3.3-70B and Llama-405B |
| [C2b-LB-02](evidence/M4.md#c2b-lb-02) | best-of-n selection by different judge models, pointwise | judges GPT-5.2, Claude Sonnet 4, GPT-4.1-mini, Gemini-2.5-flash, Llama-3.3-70B |
| [C2b-TB-01](evidence/M4.md#c2b-tb-01) | turn-level best-of-N: generator proposes N candidate actions per turn, a stronger LLM selector picks one listwise before execution | generator Qwen3.6-35B-A3B; selectors Kimi-K3 and DeepSeek-V4.1-Flash |
| [C2b-TB-02](evidence/M4.md#c2b-tb-02) | turn-level best-of-N with a stronger LLM selector | generator K2-Horizon-375B-A23B; selectors Kimi-K3, DeepSeek-V4.1-Flash |
| [C2b-OG-01](evidence/M4.md#c2b-og-01) | LLM selector (same-family, no editing) choosing one of k=5 candidates | generator Qwen3.6-35B-A3B; selectors same family (L1) and different family or size (L3) |
| [C2b-OG-02](evidence/M4.md#c2b-og-02) | LLM selector over k=5 candidates | Qwen3.6-35B-A3B |
| [C2b-OG-03](evidence/M4.md#c2b-og-03) | LLM selector over k=5 candidates | Qwen3.6-35B-A3B |
| [C2b-LJ-01](evidence/M4.md#c2b-lj-01) | single-model LLM-verifier: the generator model scores each of N=12 candidates and the top score is selected | generator and verifier Qwen3-235B |
| [C2b-LJ-02](evidence/M4.md#c2b-lj-02) | cross-model consensus: panel-majority answer over independently trained models, used as the selector over the N=12 pool | generator Qwen3-235B; panel includes Claude Sonnet 4.6 |
| [C2b-LJ-03](evidence/M4.md#c2b-lj-03) | agreement-gated cascade: a cheap two-model panel answers; on disagreement escalate to the full four-model panel | four-model cross-family panel (Qwen3-235B, DeepSeek-V3.2, Claude Sonnet 4.6, Kimi-K2.5) |
| [C2b-SB-01](evidence/M4.md#c2b-sb-01) | three different-family models each answer once; an external judge panel (Claude Sonnet, GPT-5-mini, DeepSeek-V3p2) picks the best by pairwise Bradley-Terry comparison with randomized candidate order | Claude Opus (version not given in excerpt), GPT-5.4, Gemini 2.5 Pro; judges Claude Sonnet, GPT-5-mini, DeepSeek-V3p2 |
| [C2b-SB-03](evidence/M4.md#c2b-sb-03) | best-of-3 samples of the same model (Opus x3) with the judge-panel selector | Claude Opus x3; judges Claude Sonnet, GPT-5-mini, DeepSeek-V3p2 |
| [C2b-MB-03](evidence/M4.md#c2b-mb-03) | sample the single agent three times and flag a requirement if any draw flags it | Claude Haiku 5.5 |

</details>

## Learning and judgment

### H1 · Retain planning decisions

<details>
<summary><strong>6 entries</strong> · Techniques and models</summary>

| Record | Technique | Model |
| --- | --- | --- |
| [A2-028](evidence/H1.md#a2-028) | division of decisions (observed) | Claude models in Claude Code over the window; not broken out (regressions control for model family) |
| [A2-029](evidence/H1.md#a2-029) | user domain expertise (rated, not assigned) | Claude models in Claude Code over the window; not broken out (regressions control for model family) |
| [A2-052](evidence/H1.md#a2-052) | observed developer management of agents | Unspecified |
| [A2-056](evidence/H1.md#a2-056) | AI assistance in transaction classification | platform's GenAI (not named in excerpt) |
| [C3b-PD-03](evidence/H1.md#c3b-pd-03) | AI-assisted patent drafting, effect by lawyer seniority | custom AI patent drafting assistant (model not identified) |
| [C3b-PE-01](evidence/H1.md#c3b-pe-01) | user-involved planning (user edits the LLM agent's step plan) before agent execution | GPT-3.5-turbo (LangChain plan-and-execute agent) |

</details>

### H2 · Practise without assistance

<details>
<summary><strong>21 entries</strong> · Techniques and models</summary>

| Record | Technique | Model |
| --- | --- | --- |
| [A2-038](evidence/H2.md#a2-038) | AI assistance while learning | sidebar AI assistant, model not named on the page |
| [A2-039](evidence/H2.md#a2-039) | AI interaction mode (observed, not assigned) | sidebar AI assistant, model not named on the page |
| [A2-040](evidence/H2.md#a2-040) | ChatGPT access plus training | ChatGPT (version not visible in abstract) |
| [C3b-MA-01](evidence/H2.md#c3b-ma-01) | GenAI assistance while learning to program (coding assistants, chatbots, tutors) | mixed (ChatGPT-era assistants; per-study models in Table 2) |
| [C3b-MA-02](evidence/H2.md#c3b-ma-02) | GenAI used while learning, assessed WITHOUT AI access (unassisted skill) | mixed (per-study) |
| [C3b-CR-01](evidence/H2.md#c3b-cr-01) | generative AI allowed while learning an unfamiliar topic and writing an analytical essay (any tool; mostly ChatGPT) | off-the-shelf generative AI, mostly ChatGPT (version not stated in sections read) |
| [C3b-CR-02](evidence/H2.md#c3b-cr-02) | generative AI allowed during Session One essay writing; Session Two essay written one week later without AI | ChatGPT mainly (Session One only) |
| [C3b-CR-03](evidence/H2.md#c3b-cr-03) | augmentation use (asking AI to explain concepts) rather than automation use (asking AI to generate text) | ChatGPT mainly |
| [C3b-LR-01](evidence/H2.md#c3b-lr-01) | practising a writing task with an AI writing tool that revises the text (after a lesson on writing principles) | AI writing tool (underlying model not identified in sections read); quality rated by GPT-4o, robustness with Claude ratings |
| [C3b-LR-02](evidence/H2.md#c3b-lr-02) | practising with the AI writing tool | AI writing tool (model not identified in sections read); GPT-4o rater |
| [C3b-LC-01](evidence/H2.md#c3b-lc-01) | information seeking for learning through ChatGPT | ChatGPT web (model version not stated in sections read) |
| [C3b-LU-01](evidence/H2.md#c3b-lu-01) | AI assistant (ChatGPT sidebar) available during a learning phase, then removed | GPT-5 (Experiment 1 and 3 per paper; Experiment 2 participant instructions name ChatGPT) |
| [C3b-LU-02](evidence/H2.md#c3b-lu-02) | AI assistant (GPT-5 sidebar) available for 5 reading-comprehension problems, then removed | GPT-5 |
| [C3b-LU-03](evidence/H2.md#c3b-lu-03) | using the AI for hints or clarification | ChatGPT sidebar (GPT-5 per paper) |
| [C3b-BA-01](evidence/H2.md#c3b-ba-01) | GPT-4 tutor with a standard ChatGPT-like prompt (GPT Base) during practice | OpenAI GPT-4 |
| [C3b-BA-02](evidence/H2.md#c3b-ba-02) | GPT-4 tutor prompted to give hints, not answers, with the solution and common mistakes in its prompt (GPT Tutor) | OpenAI GPT-4 |
| [C3b-PD-01](evidence/H2.md#c3b-pd-01) | three months of access to a custom AI patent-drafting assistant in ordinary work | custom AI patent drafting assistant (underlying model not identified in sections read) |
| [C3b-FP-01](evidence/H2.md#c3b-fp-01) | bounded AI support with compulsory reflection (AI may give questions, outline options, reader feedback, weaknesses, local coherence and language advice; learner writes) | generative AI tool (model not identified in sections read) |
| [C3b-WU-01](evidence/H2.md#c3b-wu-01) | low-cost on-demand AI help (each request reveals one correct object location; 0.1-point cost) | simulated AI assistant (no LLM) |
| [C3b-BU-01](evidence/H2.md#c3b-bu-01) | three months of routine exposure to AI polyp detection (CADe) in a centre's colonoscopy practice | computer-aided polyp detection (not a generative model; system not named in the summary read) |
| [C3b-PS-01](evidence/H2.md#c3b-ps-01) | a period of CADe use, then removal (three phases per endoscopist, fixed order) | GI Genius CADe software v2 (non-generative) |

</details>

### H3 · Maintain a personal failure log

<details>
<summary><strong>0 entries</strong> · Coverage note</summary>

No primary entries in this category.

</details>

### H4 · Measure on your own tasks

<details>
<summary><strong>12 entries</strong> · Techniques and models</summary>

| Record | Technique | Model |
| --- | --- | --- |
| [A2-027](evidence/H4.md#a2-027) | user pushback (observed rate) | Claude Code sessions, models not reported |
| [A2-035](evidence/H4.md#a2-035) | AI allowed (randomized per task) | whatever AI tools developers used, late 2025 (not specified) |
| [A2-036](evidence/H4.md#a2-036) | AI allowed (randomized per task) | whatever AI tools developers used, late 2025 (not specified) |
| [A2-037](evidence/H4.md#a2-037) | adopting AI coding tools (matched event study) | tool generations: autocomplete (GitHub Copilot), sync agents (Copilot agent mode, Claude Code), async agents (GitHub Agent, OpenAI Codex cloud) |
| [A2-054](evidence/H4.md#a2-054) | self-reported value change from AI | Unspecified |
| [C3b-MT-01](evidence/H4.md#c3b-mt-01) | AI tools allowed (randomized per issue; mostly Cursor Pro agent and chat with Claude 3.5/3.7 Sonnet) | Claude 3.7 Sonnet thinking 25%, Claude 3.7 Sonnet 34%, Claude 3.5 Sonnet 23%, GPT-4o 11%, Gemini 2.5 Pro 3%, o1 2% of labeled AI-allowed issues (Appendix C.3.6) |
| [C3b-MT-02](evidence/H4.md#c3b-mt-02) | developer self-estimate of AI speedup (forecast before randomization and post-hoc estimate after the study) compared with the measured effect | Claude 3.5/3.7 Sonnet mainly, via Cursor Pro |
| [C3b-MA-03](evidence/H4.md#c3b-ma-03) | GenAI coding assistant use (productivity), by setting | mostly Copilot on GPT-3 era models; one study Cursor with Sonnet (Table 1) |
| [C3b-FM-01](evidence/H4.md#c3b-fm-01) | reporting AI coding-assistant productivity from perceived markers (self-report) rather than objective markers | mixed AI coding assistants (Copilot, ChatGPT, Cursor and others) in the reviewed studies |
| [C3b-PD-02](evidence/H4.md#c3b-pd-02) | lawyers' self-reported speed gain from AI access compared with measured time on task | custom AI patent drafting assistant (model not identified) |
| [C3b-EC-01](evidence/H4.md#c3b-ec-01) | AI-generated analytical deck (ChatGPT Deep Research) plus human remediation to professional standard | ChatGPT GPT-5 with Deep Research (January 2026) |
| [C3b-WU-02](evidence/H4.md#c3b-wu-02) | predicting a person's unassisted performance from their AI-assisted performance | simulated AI assistant |

</details>
