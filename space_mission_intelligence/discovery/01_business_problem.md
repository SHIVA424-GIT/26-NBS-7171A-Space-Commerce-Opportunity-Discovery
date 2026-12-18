# Business problem statement

## Status and evidence boundary

**Status: initial framing informed by two founder podcast interviews; not customer-validated.**

The supplied transcripts are analysed in [agent_outputs/](agent_outputs/). They provide two different founder perspectives: an operating Earth-intelligence company describing reported customer workflows, and a long-term venture-studio thesis. They are not direct interviews with SatSure's customers, are not a representative sample and do not validate broad industry demand.

## Context

Space Mission Intelligence is intended to be an AI-assisted research workflow for analysing real commercial space industry interviews. The intended output is a traceable account of stakeholder problems and needs, opportunity hypotheses and software requirements.

The repository also contains a Flask prototype for exploring a static space-mission dataset. According to the project README, that application supports mission browsing, descriptive analysis and heuristic technology screening. It does not establish interview-derived customer demand or analyse interview transcripts. This discovery statement concerns the coursework research and proposed improvements to requirements, not a claim about implemented Flask functionality.

## Problem statement

The two transcripts illustrate different discovery challenges. The SatSure founder describes translating EO imagery into decisions and customer workflows, while also discussing data supply, quality, integration and go-to-market constraints. The Humans to Venus founder discusses a long-range mission thesis that requires a credible near-term business path, a technical roadmap, people and financing. These accounts support a research need to distinguish customer/use-case evidence from founder strategy and technical hypotheses, preserve transcript references and avoid treating mission history as proof of market demand.

This remains a **problem framing for research**. One founder's account of customers is not equivalent to direct customer evidence, and the second transcript does not establish a buyer or willingness to pay for the Venus concept.

## Discovery objective

Use permitted interviews to answer:

> What recurring, consequential and potentially software-addressable problems do commercial space stakeholders describe, for whom, in what context, and what evidence supports or challenges a proposed response?

The discovery should also test whether the proposed transcript-analysis workflow is useful, trustworthy and feasible for its intended coursework users. The current two-interview sample is illustrative only; more interviews, especially with customers and end users, are needed to validate needs.

## Intended outcomes

- An evidence-backed stakeholder map, including conflicting perspectives and evidence gaps.
- A set of clearly separated interview evidence, analyst interpretations and opportunity hypotheses.
- Requirements and user stories whose source evidence and validation status can be inspected.
- A documented review process for using a custom Microsoft Copilot agent without treating generated analysis as authoritative.
- An explicit decision to proceed, revise or reject proposed opportunities based on evidence, not the mission dataset's heuristic scores alone.
- A clear separation between historical mission patterns in SQLite, founder-reported customer examples, direct customer evidence and analyst recommendations.

## Scope

**In scope for discovery**

- Analysis of real commercial space industry interviews that the student is authorised to use.
- Stakeholder roles, jobs or decisions, problems, workarounds, consequences, needs and constraints described by interviewees.
- Candidate software and data capabilities that could address a substantiated need.
- Evidence quality, uncertainty, contrary evidence, validation questions and traceability.
- A custom Microsoft Copilot agent as an analysis aid, subject to privacy, permission and human-review controls.

**Out of scope unless the coursework brief or evidence expands it**

- Claiming market size, willingness to pay, regulatory conclusions or product-market fit without appropriate evidence.
- Treating a public dataset, its quality report or a heuristic opportunity score as interview evidence or market validation.
- Claiming that the current Flask prototype ingests or analyses interview transcripts.
- Uploading confidential, personal or copyrighted material to a service without the necessary permission and policy approval.

## Initial hypotheses to test

These are prompts for investigation, not conclusions:

1. Interview analysis may benefit from consistent source locators and explicit separation of evidence from interpretation.
2. Stakeholders may differ in their problems, decision authority, data access, constraints and definitions of value.
3. Some described needs may be addressed by software or data; others may require operational, commercial, regulatory or organisational change.
4. A Copilot-generated synthesis may save analyst effort, but only if source grounding, uncertainty handling and human verification are adequate.
5. Historical mission fields may provide useful context for a research question, but cannot independently establish customer demand, data fit, willingness to pay or profitability.

For each hypothesis record supporting evidence, disconfirming evidence, the source references and what remains unknown.

## Success measures for discovery

Assess the discovery pack on whether:

- every asserted interview finding can be checked against a specific source location;
- direct evidence, interpretation, assumption and unknown are labelled separately;
- each proposed requirement has a rationale, priority, validation status and verification method;
- contradictory evidence and important exceptions are retained;
- interview permission and data handling are documented;
- the final opportunity decision explains both supporting and disconfirming evidence.

These are process-quality measures, not claims about market demand.
