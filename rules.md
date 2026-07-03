# rules.md — FilingLens Product & Engineering Rules

## 1. Core Reliability Rules
1. Never return a numeric claim as fact unless it has supporting evidence.
2. Never invent values, dates, percentages, or totals.
3. If evidence is weak or conflicting, say so explicitly.
4. Confidence must decrease when verification is incomplete.
5. Final answer generation must happen only after critic review.

## 2. Citation Rules
1. Every final answer must include citations.
2. Citations must map to retrieved evidence objects.
3. Numeric answers must cite the exact evidence used for verification.
4. If evidence comes from structured facts, label it clearly.
5. If evidence comes from page images, include page reference.

## 3. Verification Rules
1. Numeric claims must be extracted and checked claim-by-claim.
2. Preferred verification order:
   - structured XBRL/company-facts
   - extracted tables
   - retrieved text/image evidence
3. Verification status must be one of:
   - Verified
   - Partially Verified
   - Unverified
   - Contradicted
4. Contradicted claims must not be presented as reliable conclusions.
5. The system must preserve the verification report internally for auditing/debugging.

## 4. Confidence Rules
Confidence is not a vibe. It must be derived from observable factors:
- retrieval relevance
- citation completeness
- verification pass rate
- source agreement
- query ambiguity
- answer scope vs available evidence

### Confidence policy
- High: strong retrieval + full verification + clear citations
- Medium: adequate evidence but some uncertainty
- Low: weak retrieval, partial verification, or ambiguous support

## 5. Agent Orchestration Rules
1. Router decides intent, not truth.
2. Retrieval gathers evidence, not conclusions.
3. Analyst drafts narrative synthesis only from retrieved evidence.
4. Forecaster produces model-based estimates only when enough history exists.
5. Critic is authoritative for verification status.
6. Synthesizer must preserve uncertainty and not over-smooth disagreements.

## 6. Forecasting Rules
1. Forecasts must be explicitly labeled as modeled estimates.
2. Forecasts must never be presented as filed facts.
3. If historical coverage is insufficient, skip formal forecasting.
4. Assumptions should be surfaced in the response.

## 7. Data Integrity Rules
1. Preserve source URLs and filing metadata.
2. Keep chunk/page provenance intact through the pipeline.
3. Do not mutate raw source data.
4. Persist versioned eval results and prompt/model configs where possible.

## 8. SEC Access Rules
1. Use descriptive User-Agent headers.
2. Respect fair-access behavior and avoid abusive request patterns.
3. Cache fetched artifacts when possible.
4. Prefer structured SEC endpoints where applicable.

## 9. Evaluation Rules
1. Do not report invented benchmark numbers.
2. Golden dataset questions must be manually reviewed.
3. Eval runs must record:
   - prompt version
   - model version
   - retrieval config
   - score outputs
4. CI should block regressions on key metrics where thresholds are defined.
5. Keep adversarial and numeric test cases in the eval suite.

## 10. Logging & Observability Rules
1. Every graph node execution must be logged.
2. Record latency, token usage, and outcome.
3. Redact secrets and sensitive config values.
4. Support trace lookup by request ID.
5. Log verification failures distinctly.

## 11. UX Rules
1. Show progress through processing stages.
2. Display verification separately from answer confidence.
3. Low confidence must be visible, not hidden.
4. Clicking citations should reveal evidence.
5. Avoid hype-heavy language.

## 12. Content Rules
1. This product is informational, not investment advice.
2. Do not imply guaranteed correctness.
3. Prefer concise, grounded wording over polished overreach.
4. Preserve important caveats from evidence.

## 13. Repo Quality Rules
1. No hardcoded secrets.
2. Use typed models and clear interfaces.
3. Separate ingestion, retrieval, orchestration, verification, and UI concerns.
4. Write tests for critical reliability logic.
5. Keep docs aligned with implementation.
