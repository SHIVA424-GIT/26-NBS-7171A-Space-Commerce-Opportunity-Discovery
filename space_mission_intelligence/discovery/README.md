# Space Mission Intelligence — Discovery

This folder contains the coursework discovery pack for the proposed Space Mission Intelligence research assistant. The intended research is to analyse **real commercial space industry interviews** and turn traceable interview evidence into stakeholder problems, needs, opportunity hypotheses and software requirements.

## Important evidence boundary

Two founder podcast transcripts have now been analysed: Prateep Basu of SatSure and Guillermo Söhnlein of Humans to Venus. The analyses and cross-interview comparison are in [agent_outputs/](agent_outputs/). They provide founder accounts, not direct interviews with the customers described, and are a small non-representative sample. Requirements and stories informed by them remain recommendations until validated with intended application users and, where relevant, actual customers.

Do not treat historical mission data or its opportunity score as proof of customer demand, market size or profitability.

The existing Flask application is a separate, local-first mission-data prototype. Its README describes dashboard, mission search, descriptive analysis and heuristic opportunity screening. This discovery pack does not modify or claim that the current application processes interview transcripts.

## Document index

1. [Business problem statement](01_business_problem.md) — framing, objectives, boundaries and validation plan.
2. [Stakeholder analysis](02_stakeholder_analysis.md) — candidate stakeholder map with assumptions to validate.
3. [Requirements](03_requirements.md) — provisional functional and non-functional requirements.
4. [User stories](04_user_stories.md) — proposed stories and testable acceptance criteria.
5. [Requirements traceability matrix](05_traceability_matrix.md) — links between research evidence, needs, requirements, stories and verification.
6. [Interview analysis templates](06_interview_analysis_template.md) — source register, per-interview analysis and cross-interview synthesis.
7. [Interview questions](07_interview_questions.md) — neutral interview prompts and transcript-analysis questions.
8. [Copilot agent workflow](08_copilot_agent_workflow.md) — how a custom Microsoft Copilot agent can use permitted transcripts and how to review its output.
9. [Custom agent instructions](agent_instructions.md) — the instruction file to use as the agent's core behaviour guidance.
10. [Transcript analysis outputs](agent_outputs/README.md) — individual analyses, comparison, source register and evidence caveats.

## Suggested workflow

1. Confirm the coursework brief, intended users and the current application boundary.
2. Obtain interview materials lawfully; record consent, use restrictions and anonymisation needs before uploading them to any AI service.
3. Add source metadata to the interview register and retain an unaltered, access-controlled source copy.
4. Use the analysis template and agent instructions to extract evidence with page, section, paragraph or timestamp locators.
5. Review every claim, quotation and interpretation against the source. Keep conflicting and negative evidence.
6. Derive and prioritise requirements only when supported, or explicitly label them as assumptions awaiting validation.
7. Update the traceability matrix and verify each proposed requirement against its acceptance criteria.

## Evidence labels

- **Direct evidence** — a faithful paraphrase or exact quotation tied to a source locator.
- **Interpretation** — an analyst's reasoned reading of direct evidence; state the rationale.
- **Assumption / hypothesis** — a proposition not established by the available interviews.
- **Unknown / gap** — information the sources do not provide.
- **Requirement / design proposal** — a proposed product behaviour, not itself evidence that a stakeholder wants it.

Use the status values `Not researched`, `Evidence collected`, `Analysed`, `Validated`, `Disputed` and `Out of scope` consistently. Do not mark a claim `Validated` solely because an AI generated it.

## Interview evidence register

This register records sources analysed to date; add rows as further permitted sources are reviewed. Do not put sensitive transcript content or personal data in this index.

| Source ID | Interview / source title | Date | Participant role (anonymised) | Organisation type (if permitted) | Consent / permitted use confirmed? | Transcript locator scheme | Analysis status |
|---|---|---|---|---|---|---|---|
| INT-001 | Space Business Podcast #153 — Earth Intelligence | Not stated in transcript file | Prateep Basu, co-founder and CEO (per user/file) | Earth-observation / Earth intelligence | User supplied for analysis; source consent/licence not established in file | Elapsed timestamps | Analysed; founder-reported customer evidence only |
| INT-002 | Space Business Podcast #101 — Humans to Venus | Not stated in transcript file | Guillermo Söhnlein, founder and chairman (per file) | Venture studio / long-horizon human spaceflight concept | User supplied for analysis; source consent/licence not established in file | Elapsed timestamps | Analysed; no paying customer evidence identified |

## Submission checks

- No blank evidence field has been presented as a finding.
- Every direct claim has a source ID and precise locator, where available.
- Founder-reported customer needs are not described as direct customer interviews.
- The supplied podcast transcripts appear auto-transcribed; verify exact quotations against audio.
- Quotations are brief and match the supplied transcript text; verify them against the original audio and confirm permitted use before formal submission or redistribution.
- Interviewee and organisation identities are anonymised where required.
- Requirements and stories distinguish evidence-backed needs from hypotheses.
- The custom agent's access, retention and sharing settings have been checked against the applicable Microsoft tenant and coursework rules.
