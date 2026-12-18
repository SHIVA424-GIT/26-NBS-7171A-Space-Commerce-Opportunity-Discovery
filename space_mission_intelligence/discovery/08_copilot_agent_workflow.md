# Using a custom Microsoft Copilot agent with interview transcripts

## Purpose

A custom Microsoft Copilot agent can help a student researcher organise and analyse permitted commercial space interview transcripts. It can draft evidence summaries, identify candidate themes and propose traceable requirements. It is an **analysis aid**, not the research source, an independent fact-checker or a substitute for human judgement.

This document describes a platform-neutral workflow. Exact capabilities, grounding behaviour, citation format, data retention and access controls depend on the Copilot product, tenant configuration, licensing and institutional policy in use. Confirm those details before adding any transcript as a knowledge source.

## Before adding a transcript

1. Confirm consent and permitted use for transcription, analysis, storage and any AI processing.
2. Check university ethics requirements, confidentiality commitments, copyright/licence terms, applicable law and organisational restrictions.
3. Ask the relevant supervisor, data owner or Microsoft tenant administrator whether the chosen Copilot product and configuration are approved for this material.
4. Identify whether the transcript contains personal, commercially sensitive, export-controlled, classified or otherwise restricted information. Do not upload material if its classification or permission is uncertain.
5. Minimise personal data. Anonymise or redact only where permitted and in a way that preserves analytical meaning; keep any re-identification key separately in an approved location.
6. Keep an unaltered source copy in an access-controlled approved location. Use a separate working copy if redactions or formatting are needed.
7. Record source ID, consent/use status, allowed service, locator scheme and access/retention conditions in the interview register. Do not put sensitive transcript content in general project documentation.

## Suggested analysis workflow

### 1. Prepare and identify the source

- Assign a non-identifying source ID such as `INT-001`.
- Record the transcript's locator scheme: pages, timestamps, sections or paragraph numbers.
- If formatting changes could invalidate page or line numbers, use timestamps or stable paragraph IDs and preserve the original.
- Tell the agent the source ID and locator convention. Do not ask it to guess a location.

### 2. Ask for extraction before synthesis

Use the instructions in [agent_instructions.md](agent_instructions.md). First request a source-grounded evidence log with separate labels for direct evidence, interpretation, assumptions and unknowns. Ask for a locator for every direct evidence item and for an explicit statement when the source does not answer a question.

Do not start with “find the business opportunity” alone: that encourages premature solution framing. Extract problems, contexts, workarounds, consequences and constraints before drafting any product response.

### 3. Analyse at the correct level

- Review one interview at a time before comparing across sources.
- Keep each interviewee's role and context attached to their statements.
- When a founder or executive describes a customer's experience, label it founder-reported; do not present it as direct customer testimony.
- Treat a paraphrase as a paraphrase; use quotation marks only for wording verified as exact.
- Ask for contrary evidence and evidence that weakens a proposed interpretation.
- Do not infer recurrence, market prevalence or willingness to pay from a single interview.

### 4. Derive requirements as hypotheses

Only after reviewing the evidence, ask the agent to propose candidate requirements and user stories. Require each to cite evidence IDs and source locators, explain any inference and list unresolved questions. Record unsupported but potentially useful ideas as hypotheses, not findings.

### 5. Human verification

The researcher must open the original source and check every quotation, locator, attribution, number and material claim. Correct or discard unsupported output. Compare the agent's synthesis against the full interview, not only the excerpts it selected. Record significant corrections and reviewer decisions in the analysis log.

### 6. Cross-interview synthesis

Compare only interviews that have been individually checked. State the reviewed source set and denominator for any recurrence count. Preserve different roles, contexts and opposing views. A small or purposive coursework sample cannot establish industry-wide prevalence unless the study design supports that conclusion.

### 7. Export and retain appropriately

Copy only reviewed, necessary results into the coursework documents. Preserve source IDs, locators, evidence labels, uncertainty and status. Store source material and analysis only in approved locations, follow retention/deletion rules, and avoid sharing more than the consent permits.

## Prompt patterns

Use these as starting points and adapt them to the permitted source and locator scheme.

### Evidence extraction

> Analyse only source `INT-___` provided for this task. Extract candidate evidence about the interviewee's role, context, tasks, problems, needs, workarounds, consequences, decision process and constraints. For each item give an evidence ID, the source locator, a concise faithful paraphrase and whether it is direct evidence, interpretation, assumption or unknown. Do not invent quotations or locators. If the source does not answer a field, say “not stated in this source.” Include ambiguity and possible contrary evidence.

### Check a proposed interpretation

> Check this interpretation against source `INT-___`: [paste interpretation]. Find supporting and disconfirming passages, with exact source locators. Separate what the interviewee explicitly said from inference. If no passage supports the interpretation, state that clearly. Do not improve the interpretation by adding facts.

### Requirement derivation

> Using only the reviewed evidence IDs [list IDs], propose candidate software or data requirements. For each, provide the stakeholder need, evidence references, inference made, an alternative or non-software explanation, an acceptance criterion, uncertainty and a follow-up question. Label every proposal as provisional; do not claim that a stakeholder requested it unless the cited source explicitly supports that claim.

### Cross-interview synthesis

> Compare the individually reviewed sources [list source IDs]. Report themes with supporting evidence IDs and locators, number of distinct interviews supporting each theme, total interviews reviewed, differences in context and contrary evidence. Do not count multiple excerpts from one interview as multiple participants. Do not generalise beyond this sample.

## Limitations and safeguards

- A generated citation may be missing, imprecise or incorrect. Check it in the original.
- A fluent summary can omit qualifications, disagreement or negative cases. Review the full source.
- The agent cannot establish consent, legal permission, commercial validity or truth beyond the material and tools available.
- A source file's presence in a Copilot knowledge base is not proof that its use is authorised.
- Do not ask the agent to reveal or reconstruct redacted identities or confidential details.
- Do not put secrets, credentials or sensitive transcript extracts in prompts, logs or files outside approved controls.
- If the agent cannot cite a passage or is uncertain, preserve that uncertainty; do not prompt it to guess.

## Agent evaluation record

Before relying on the workflow, test it with a permitted, non-sensitive sample and record:

| Test | Result |
|---|---|
| Test source ID and permission status | [Complete] |
| Copilot product / tenant configuration checked | [Complete] |
| Locator accuracy on checked examples | [Complete; include pass count and sample size] |
| Unsupported-claim handling | [Complete] |
| Treatment of ambiguity and contradictory evidence | [Complete] |
| Privacy, retention and access controls confirmed by | [Complete] |
| Human reviewer and review date | [Complete] |
| Limitations / decision on appropriate use | [Complete] |
