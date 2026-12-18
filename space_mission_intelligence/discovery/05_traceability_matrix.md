# Requirements traceability matrix

## Purpose and status

Use this matrix to trace **actual interview evidence** through stakeholder needs, proposed requirements, user stories and verification. The two supplied podcast transcripts are founder interviews; customer needs they report are not direct customer testimony. Requirement and story IDs refer to [Requirements](03_requirements.md) and [User stories](04_user_stories.md). Evidence-informed recommendations are not validated customer requirements.

Add one row per distinct evidence-to-requirement relationship. Reuse an evidence ID where appropriate, and preserve disagreements as separate rows rather than forcing a single conclusion.

## Evidence-to-requirement matrix

| Evidence ID | Source ID + precise locator | Evidence label and concise evidence note | Stakeholder need (validated / provisional) | Requirement ID | User story ID | Verification method / acceptance criteria | Status / uncertainty / contrary evidence |
|---|---|---|---|---|---|---|---|
| EVD-___ | [INT-___, page / timestamp / section / paragraph] | [Complete after checking source; no invented quotations] | [Complete; identify inference if any] | [FR/NFR-___ or pending] | [US-___ or pending] | [Test / review method] | [Not researched / evidence collected / analysed / validated / disputed] |
| EVD-___ | [INT-___, page / timestamp / section / paragraph] | [Complete after checking source; no invented quotations] | [Complete; identify inference if any] | [FR/NFR-___ or pending] | [US-___ or pending] | [Test / review method] | [Not researched / evidence collected / analysed / validated / disputed] |

## Transcript evidence mapped to requirements

| Evidence ID | Source + locator | Evidence note / label | Need or implication | Requirement | Story | Verification / status |
|---|---|---|---|---|---|---|
| EVD-INT001-01 | INT-001, 03:18–07:15 | **Founder-reported:** non-space users need decision insights, not imagery alone; lending-related outputs need assurance. | Capture user decision, outcome and confidence/assurance needs; validate with actual customers. | FR-05, FR-13 | US-08 | Interview claims traceable; customer validation still required |
| EVD-INT001-02 | INT-001, 08:26–14:22 | **Direct founder account:** cross-functional team and domain learning; vertical focus; direct early discovery and later integration/channel partners. | Record vertical, buyer/workflow, maturity stage, channel and integration needs. | FR-06, FR-13 | US-08 | Evidence reviewed; recommendation not customer-validated |
| EVD-INT001-03 | INT-001, 17:04–19:45 | **Direct founder account:** API/report for banks, dashboard for aviation; backend ingestion, model management, orchestration, data quality and deployment. | Capture delivery interface, workflow fit, data platform and integration requirements. | FR-05, FR-13, FR-14 | US-08, US-09 | Founder-reported examples; direct user testing absent |
| EVD-INT001-04 | INT-001, 22:16–26:42 | **Direct founder account:** data coverage, availability, image characteristics and cross-provider harmonisation affect analytics. | Record evidence-based EO data characteristics and identify unavailable mission-data fields. | FR-14 | US-09 | Evidence reviewed; current schema does not list these image measures |
| EVD-INT001-05 | INT-001, 29:27–30:23 | **Direct founder account:** success criteria and willingness to pay for hyperspectral insight remain uncertain in discussed segments. | Keep technology opportunity distinct from validated use case and willingness to pay. | FR-05, FR-13 | US-08 | Unknown until customer validation |
| EVD-INT001-06 | INT-001, 31:32–35:27 | **Direct founder account:** capture-to-downlink-to-use gaps; vertical integration is discussed as a trade-off affecting control, margins, pricing and service terms. | Record value-chain dependencies and do not assume vertical integration is always beneficial. | FR-14, FR-15 | US-09 | Evidence reviewed; economics not quantified in transcript |
| EVD-INT002-01 | INT-002, 15:09–18:36 | **Direct founder account:** ambitious vision risks low credibility unless paired with a reasonable near-term business model and path. | Separate long-term goal from commercial stepping stones. | FR-15 | US-10 | Founder strategy; no customer validation |
| EVD-INT002-02 | INT-002, 22:42–27:46 | **Direct founder account:** technical roadmap, demonstrations, reliable transport and resourcing matter; detailed tonnage analysis was not done. | Record dependencies and planning unknowns; do not fabricate estimates. | FR-15 | US-10 | Evidence reviewed; technical/economic feasibility unverified |
| EVD-INT002-03 | INT-002, 33:08–39:46 | **Direct founder account:** venture studio proposes multiple ventures and an incubation process including customer discovery, market research, MVP and business planning. | Keep opportunity validation and venture roadmap explicit. | FR-05, FR-15 | US-10 | Describes the founder's model; no outcomes supplied |
| EVD-APP-01 | Project README, dataset and opportunity-score description | **Project constraint / design safeguard:** SQLite mission records and a heuristic score describe the supplied dataset; README cautions against treating the score as demand or profitability. | Label indicator inputs and limits; keep mission analysis separate from customer evidence. | FR-16, NFR-11 | US-11 | Documentation requirement; implementation not inspected or changed in this task |

## Requirement coverage summary

Coverage reflects the two transcripts and project README reviewed for this update. “No evidence recorded” is a gap, not evidence that a need does not exist.

| Requirement ID | Requirement summary | Supporting evidence IDs | Disconfirming / conflicting evidence IDs | Affected stakeholder(s) | Verification result | Status / decision rationale |
|---|---|---|---|---|---|---|
| FR-01–FR-04, FR-07–FR-12 | See requirements document | No direct evidence mapped yet | None recorded | Student analyst / intended users to validate | Not tested | Proposed; process requirements |
| FR-05–FR-06, FR-13–FR-15 | Opportunity and commercial-analysis requirements | EVD-INT001-01–06; EVD-INT002-01–03 | No direct customer evidence in these interviews | Reported commercial customers, founders, venture teams | Not tested with intended application users | Evidence-informed proposals; customer validation required |
| FR-16, NFR-11 | Interpret historical mission indicators carefully | EVD-APP-01; interviews provide context, not market proof | None recorded | Flask application users / coursework readers | Not tested in UI as part of this work | Recommended safeguard; Flask implementation unchanged |
| NFR-01–NFR-10 | See requirements document | Process evidence and coursework safeguards | None recorded | Student analyst / coursework constraints | Not tested | Proposed; thresholds and policies to confirm |

## Traceability rules

1. Give each source excerpt or evidence item a stable ID (for example, `EVD-001`) and cite a source locator precise enough for another reviewer to find it.
2. Keep the evidence note faithful and concise. Put exact quotations in quotation marks only after checking every word against the source and confirming permission.
3. Link a need to the evidence that supports it; label any analyst inference.
4. Link a requirement to a need or mark it as a hypothesis awaiting validation.
5. Link a story to its requirement and acceptance criteria. One story may map to multiple requirements, but record each relationship.
6. Record verification separately from interview evidence: passing a prototype test does not prove market demand.
7. Retain negative, conflicting and contextual evidence. Do not count multiple excerpts from one interview as multiple independent interviewees.
8. When reporting recurrence, define the reviewed sample and denominator, and avoid generalising beyond it.
