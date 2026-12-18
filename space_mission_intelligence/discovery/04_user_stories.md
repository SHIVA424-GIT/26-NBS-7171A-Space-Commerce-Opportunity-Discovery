# User stories and acceptance criteria

## Status

US-01–US-07 are proposed workflow stories. US-08–US-11 are **evidence-informed analyst recommendations** prompted by the two founder interviews. None is a direct customer request or proof of demand; the SatSure customer examples are reported by its CEO, and the Humans to Venus interview does not establish a paying customer. Validate the actors and benefits with the coursework brief and intended users.

## Stories

### US-01 — Register permitted interview sources

As a student researcher, I want to register an interview's source ID, allowed-use status and locator format, so that I can use evidence responsibly and locate it again.

**Related requirements:** FR-01, NFR-02

**Acceptance criteria**

- **Given** a candidate transcript, **when** I add it to the source register, **then** I record its anonymised ID, source type, locator scheme and permission status.
- **Given** permission or a use restriction is unknown, **when** I prepare to process the transcript, **then** I mark it as needing confirmation and do not treat it as approved for AI upload.
- **Given** identifying information is not needed for analysis, **when** I prepare a working copy, **then** I use the least identifying version permitted by the consent and coursework rules.

### US-02 — Verify an interview insight

As a student researcher, I want each reported interview insight to point to a source location, so that a reviewer can check what was actually said.

**Related requirements:** FR-02, FR-03, NFR-01, NFR-03

**Acceptance criteria**

- **Given** an interview-derived claim, **when** I include it in the analysis, **then** I attach a source ID and page, timestamp, section or paragraph locator where available.
- **Given** a precise locator cannot be established, **when** I record the claim, **then** I label it “locator missing — verify before use” rather than inventing one.
- **Given** I include a direct quotation, **when** I check it against the source, **then** the wording is exact, the locator is present and the quotation is permitted for the intended use.

### US-03 — Separate evidence from interpretation

As a student researcher, I want evidence, interpretation, assumptions and unknowns labelled separately, so that AI-generated or analyst reasoning is not mistaken for an interviewee's statement.

**Related requirements:** FR-03, FR-09, NFR-03

**Acceptance criteria**

- **Given** an analysis statement, **when** it is recorded, **then** it has one of the defined evidence labels.
- **Given** a proposed product capability is not explicitly requested in a source, **when** I describe it, **then** I label it as a product proposal or hypothesis and link its rationale.
- **Given** two sources conflict, **when** I synthesise them, **then** I preserve both positions and identify the disagreement rather than averaging it away.

### US-04 — Capture a stakeholder problem and current approach

As a student researcher, I want to record a stakeholder's context, problem, workaround and consequence, so that I can understand the need before proposing a solution.

**Related requirements:** FR-04, FR-05

**Acceptance criteria**

- **Given** a source describes a problem, **when** I complete the interview analysis template, **then** I record the stakeholder role and source locator with the problem.
- **Given** the source does not describe a workaround or consequence, **when** I complete the template, **then** I record that it was not stated and add a follow-up question rather than inferring an answer.
- **Given** I propose a software or data response, **when** I record it, **then** I link it to the evidenced need or label the need as an unvalidated hypothesis.

### US-05 — Compare evidence across interviews carefully

As a student researcher, I want to compare themes across the interviews I have reviewed, so that I can identify recurrence without implying the sample represents the whole industry.

**Related requirements:** FR-09, FR-10

**Acceptance criteria**

- **Given** I describe a recurring theme, **when** I report it, **then** I state the number of reviewed interviews that support it and the total reviewed for that comparison.
- **Given** an interview provides contrary evidence or a materially different context, **when** I report a theme, **then** I include that qualification or reference the exception.
- **Given** the sample is small or selected in a limited way, **when** I discuss prevalence, **then** I state the sampling limitation and do not generalise to the entire commercial space sector.

### US-06 — Derive and trace a proposed requirement

As a student researcher, I want to connect each proposed requirement to a stakeholder need, source evidence and verification method, so that I can justify and assess the requirement.

**Related requirements:** FR-05, FR-07, FR-08

**Acceptance criteria**

- **Given** I create a requirement, **when** I enter it in the requirements list, **then** it has a stable ID, rationale, status and proposed verification method.
- **Given** the requirement is based on interview evidence, **when** I add it to the traceability matrix, **then** I link it to the source evidence and stakeholder need.
- **Given** no source supports the requirement yet, **when** I include it, **then** I label it as a hypothesis awaiting validation.

### US-07 — Review a Copilot-generated draft

As a student researcher, I want to compare Copilot's draft analysis with the permitted transcript, so that unsupported or inaccurate AI output is corrected before use.

**Related requirements:** FR-11, NFR-03, NFR-04, NFR-07, NFR-08

**Acceptance criteria**

- **Given** Copilot returns an insight, **when** I review it, **then** I can locate and verify its cited source passage or mark it unsupported.
- **Given** Copilot supplies a quotation, statistic or attribution, **when** it cannot be verified verbatim in the source, **then** I remove or correct it and record the issue.
- **Given** the analysis is reviewed, **when** I retain the final version, **then** I can distinguish source evidence from generated draft and human edits.

### US-08 — Assess customer and workflow fit

As a student analyst, I want to record the user, business decision, current alternative and measurable outcome for an opportunity, so that I can assess customer value rather than equating a space technology with demand.

**Related requirements:** FR-05, FR-06, FR-13

**Evidence basis:** INT-001, 03:18–07:15 and 29:27–30:23. Basu reports that institutional users need decision insights and assurance, and that success criteria and willingness to pay for some data products remain uncertain. This is founder-reported evidence, not direct customer validation.

**Acceptance criteria**

- **Given** I record an opportunity, **when** I describe its intended use, **then** I identify the user and task/decision, or mark either as unknown.
- **Given** I claim an expected benefit, **when** I add it, **then** I state a measurable outcome or an open question for validating one.
- **Given** the evidence comes from a founder describing a customer, **when** I record it, **then** I label it “founder-reported” and do not label it direct customer evidence.
- **Given** no buyer, payer or willingness-to-pay evidence is supplied, **when** I assess commercial viability, **then** I record it as unknown rather than infer it.

### US-09 — Check EO data suitability and limits

As a student analyst, I want to record which EO data characteristics a use case depends on and whether the available source contains them, so that I do not make unsupported claims about analytical capability.

**Related requirements:** FR-14, NFR-01, NFR-11

**Evidence basis:** INT-001, 22:16–26:42 and 31:32–33:35. Basu discusses coverage, availability, image characteristics, harmonisation and the capture-to-use data gap. These EO-specific measures are not listed in the current mission dataset schema described by the project README.

**Acceptance criteria**

- **Given** an opportunity depends on imagery or data, **when** I document its requirements, **then** I record only data characteristics supported by a cited source or mark them as questions.
- **Given** a requested characteristic is absent from the SQLite dataset schema, **when** I analyse historical missions, **then** I identify it as unavailable instead of treating a general “Technology Used” field as a substitute.
- **Given** I report a mission-data pattern, **when** I interpret it, **then** I distinguish the historical pattern from current customer demand, imagery quality or product performance.

### US-10 — Separate long-term vision from a staged path

As a student analyst, I want to record near-term business steps, technical demonstrations, dependencies and planning gaps for a long-horizon opportunity, so that its ambition is not mistaken for a validated or funded plan.

**Related requirements:** FR-05, FR-15

**Evidence basis:** INT-002, 15:09–18:36 and 22:42–27:46. Söhnlein stresses a near-term business path and describes transport and technology demonstrations as dependencies; the transcript also records that detailed tonnage planning had not been completed.

**Acceptance criteria**

- **Given** an opportunity has a long-term goal, **when** I document its roadmap, **then** I distinguish the stated goal from near-term milestones and mark any missing cost, mass, schedule or funding estimate as unknown.
- **Given** a milestone depends on an external technology or provider, **when** I record it, **then** I label the dependency and do not imply a commitment or agreement unless the source states one.
- **Given** the transcript describes a proposed concept, **when** I assess feasibility, **then** I distinguish the founder's view from independent technical or commercial validation.

### US-11 — Interpret historical mission indicators carefully

As a user of Space Mission Intelligence, I want to see the source fields and limitations behind a historical mission indicator, so that I do not mistake descriptive mission activity for market demand or profitability.

**Related requirements:** FR-16, NFR-01, NFR-11

**Evidence basis:** Analyst recommendation informed by both interviews' emphasis on customer value and business viability, and by the project's documented dataset/provenance caveat. Neither interview establishes that mission counts, budgets or success rates are commercial demand measures.

**Acceptance criteria**

- **Given** an indicator is presented, **when** I inspect it, **then** I can identify the source fields and how the indicator is calculated.
- **Given** the indicator uses historical mission frequency, budget or reported success, **when** it is displayed or discussed, **then** it is labelled descriptive and not a measure of demand, market size, return or profitability.
- **Given** dataset provenance, field meaning or completeness is uncertain, **when** I make a conclusion, **then** I surface that limitation and avoid a stronger claim than the data supports.

## Story review checklist

- Is the actor specific and supported by the project scope or evidence?
- Is the benefit meaningful and observable rather than an assumed market outcome?
- Are the acceptance criteria testable and consistent with privacy and evidence rules?
- Is the story tagged with source evidence or explicitly identified as provisional?
- Is a founder's account of a customer's need clearly distinguished from direct customer evidence?
