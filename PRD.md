# PRD.md — FilingLens

## 1. Product Overview
FilingLens is an agentic multimodal retrieval-augmented generation (RAG) system for SEC financial filings. It ingests real 10-K and 10-Q filings, retrieves both text and page-image evidence, routes user queries through a multi-agent workflow, verifies numeric claims against structured data, and returns grounded answers with citations and confidence scoring.

The system is designed to solve a known reliability problem in financial-document QA: tables, footnotes, charts, and layout-heavy disclosures often break naive text-only RAG. FilingLens addresses that by combining multimodal retrieval with a dedicated verification layer.

## 2. Problem Statement
Generic RAG systems often fail on financial filings because:
- important values live in tables or visually structured sections,
- OCR/text extraction can lose layout and context,
- models hallucinate numeric claims when evidence is incomplete,
- most demos lack evaluation, observability, and guardrails.

Users need a system that can answer financial-document questions more reliably than a basic “chat with your PDF” workflow.

## 3. Product Vision
Build a portfolio-grade AI system that demonstrates production-relevant competencies:
- multimodal retrieval,
- agent orchestration,
- numeric verification,
- evaluation pipelines,
- and observability.

## 4. Target Users
### Primary
- recruiters and interviewers evaluating AI engineering skill
- hiring managers for RAG / agentic AI roles
- engineers exploring trustworthy financial QA systems

### Secondary
- students and candidates building portfolio projects
- analysts who need grounded answers from filings

## 5. Jobs To Be Done
### User JTBD
- “Help me answer questions from SEC filings without losing table/chart fidelity.”
- “Show me where an answer came from.”
- “Tell me how confident the system is.”
- “Verify that reported numbers are grounded in extracted evidence.”

### Builder JTBD
- “Demonstrate end-to-end AI engineering beyond a toy chatbot.”
- “Show competence in LangGraph, hybrid retrieval, evals, and observability.”
- “Produce measurable, interview-ready project outcomes.”

## 6. Core Use Cases
1. User selects a company and filing, then asks:
   - “What were the main risk-factor changes quarter over quarter?”
   - “What did management cite as the primary drivers of revenue growth?”
   - “What was operating income in the latest quarter?”
   - “Compare inventory trends over the last 8 quarters.”
2. System retrieves multimodal evidence.
3. Specialist agents produce answer drafts.
4. Critic verifies numeric claims.
5. Final answer is returned with citations, evidence, and confidence.

## 7. Scope

### In Scope for MVP
- SEC 10-K / 10-Q ingestion
- filing metadata storage
- text chunk extraction
- page-image retrieval
- hybrid retrieval + reranking
- LangGraph multi-agent workflow
- numeric verification against XBRL/company-facts
- frontend for filing selection and Q&A
- eval harness
- tracing / observability
- CI regression gate for evals

### Out of Scope for MVP
- non-US filing systems
- premium data providers
- real trading recommendations
- authenticated multi-tenant enterprise access control
- advanced portfolio analytics
- full broker/research workflows

## 8. Functional Requirements

### FR1. Filing ingestion
- ingest filings from SEC EDGAR APIs
- support ticker/company lookup
- persist filing metadata and source links
- fetch and store company-facts / XBRL structured data
- extract text and preserve source sections/pages where possible

### FR2. Evidence storage
- store text chunks with section metadata
- store page-image references and embeddings
- maintain links between chunks/pages and filing IDs

### FR3. Retrieval
- retrieve top-k text chunks
- retrieve top-k page images
- rerank across modalities
- return evidence set with provenance

### FR4. Routing
- classify query into one or more types:
  - narrative
  - numeric factual
  - comparative
  - forecasting
  - unsupported / ambiguous

### FR5. Analyst agent
- synthesize narrative answers from retrieved evidence
- avoid unsupported claims
- include evidence references

### FR6. Forecaster agent
- use structured historical numeric series
- generate quantitative trend summaries
- optionally forecast if enough history exists

### FR7. Critic agent
- detect numeric claims
- verify them against structured and/or extracted evidence
- flag unsupported or mismatched values
- produce verification summary

### FR8. Synthesizer
- merge approved outputs
- attach citations
- compute confidence score
- present limitations where applicable

### FR9. UI
- filing selection
- chat input
- evidence panel
- confidence indicator
- verification badge
- developer trace panel

### FR10. Evaluation
- golden dataset support
- run automated RAG evaluation
- persist eval results
- compare runs

## 9. Non-Functional Requirements
- response traceability
- modular design
- reproducibility of eval runs
- secure secret handling
- acceptable latency for demo use
- strong typing and testability
- graceful failure on low-confidence retrieval

## 10. Success Metrics
### Product metrics
- % of answers with valid citations
- numeric verification pass rate
- answer faithfulness score
- context precision / answer relevancy
- p95 latency
- cost per query

### Portfolio metrics
- recruiter/interviewer comprehension within 3 minutes
- demo reliability on representative questions
- ability to explain architecture, tradeoffs, and eval results clearly

## 11. Risks
- EDGAR parsing variability
- page-image extraction inconsistency
- multimodal embedding complexity
- reranking performance
- overclaiming confidence without strong calibration
- limited forecasting value if history is sparse or noisy

## 12. Mitigations
- maintain fallback parsing path
- separate evidence modalities cleanly
- require verifier pass for numeric answers
- show “insufficient evidence” explicitly
- log retrieval and verification outcomes for debugging

## 13. MVP Acceptance Criteria
The MVP is accepted when:
1. A user can ingest and browse real SEC filings.
2. The app answers at least narrative and numeric questions with citations.
3. Multimodal retrieval returns both text and page-image evidence.
4. Numeric claims are checked before final output.
5. Confidence score and verification summary are visible.
6. Evals run locally and in CI.
7. Traces exist for each graph node.

## 14. Future Extensions
- MCP server for retrieval/verification tools
- NSE/BSE or other regional filing support
- analyst watchlists
- quarterly diffing dashboard
- scenario analysis and sensitivity testing
