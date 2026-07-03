Build a production-style MVP called **FilingLens**: an agentic multimodal RAG application for SEC financial filings (10-K, 10-Q) that answers user questions with citations, confidence scoring, and numeric hallucination checks.

## Core product goal
Create a portfolio-grade system that demonstrates:
1. ingestion of real SEC filings from EDGAR,
2. multimodal retrieval over both text chunks and filing page images,
3. a LangGraph multi-agent workflow,
4. numeric verification against structured filing data,
5. evaluation with a golden dataset,
6. observability for latency, token usage, and cost.

This is not a toy “chat with your PDF” app. The system must be optimized for reliability on financial documents where tables, footnotes, and charts matter.

## Product name
FilingLens

## Primary use case
A user selects a public company and filing, asks a financial or narrative question, and receives:
- a grounded answer,
- page/file citations,
- extracted supporting evidence,
- a confidence score,
- and a verification result for numeric claims.

## Required functional scope

### 1. Filing ingestion
- Pull real SEC filings using the EDGAR APIs.
- Support at minimum:
  - 10-K
  - 10-Q
- Store filing metadata, raw filing text, sectionized text, page images if available, and structured XBRL/company-facts data.
- Use SEC-compliant request headers with descriptive User-Agent.

### 2. Multimodal retrieval
Implement hybrid retrieval with:
- text embeddings for prose,
- page-image embeddings for visually rich pages,
- reranking across both modalities.

Required retrieval behavior:
- retrieve relevant text chunks,
- retrieve relevant page images,
- return evidence objects with modality, page/section, score, and source link.

### 3. LangGraph multi-agent workflow
Implement a checkpointed LangGraph graph with these logical roles:
- **Router agent**: classify query type
- **Hybrid retrieval node**: gather multimodal evidence
- **Analyst agent**: answer narrative/qualitative questions
- **Forecaster agent**: answer quantitative trend/forecast questions using structured numeric history
- **Critic agent**: verify factual and numeric claims against evidence and structured data
- **Synthesizer agent**: compose final answer with citations and confidence

The final answer must not be returned until critic verification finishes.

### 4. Numeric verification
This is a hard requirement.
- Detect numeric claims in draft answers.
- Cross-check them against structured XBRL/company-facts or extracted table data.
- Flag mismatches.
- Lower confidence when evidence is weak or verification fails.
- Never fabricate a number.
- If a number cannot be verified, say so explicitly.

### 5. Answer format
Each answer must include:
- concise answer,
- supporting evidence,
- citations,
- confidence score,
- verification summary,
- limitations/disclaimer if evidence is partial.

### 6. Evaluation
Add a real evaluation harness:
- golden dataset of 75–100 questions across factual, numeric, comparative, and adversarial queries,
- RAG evaluation using RAGAS or DeepEval,
- store eval runs and scores,
- support regression comparison across prompt/model changes.

### 7. Observability
Instrument the app for:
- per-node latency,
- token usage,
- cost,
- retrieval scores,
- verification pass/fail,
- overall request trace.

Use Langfuse or Phoenix.

### 8. Frontend
Build a clean MVP UI with:
- company search / ticker input,
- filing selector,
- chat/query interface,
- answer panel,
- evidence panel,
- citations,
- confidence indicator,
- verification badge,
- trace/debug drawer for dev mode.

### 9. Deployment
- FastAPI backend
- React frontend (preferred) or Streamlit if needed for faster MVP
- Dockerized services
- PostgreSQL
- Qdrant or pgvector for vector storage
- deployable on Render/Fly.io

## Recommended stack

### Backend
- Python 3.11+
- FastAPI
- LangGraph
- Pydantic
- SQLAlchemy
- Alembic
- httpx

### Retrieval / parsing
- text embeddings: BGE-large or E5-large
- multimodal/page embeddings: ColQwen2 / ColPali-compatible approach
- reranker: cross-encoder or compatible reranker
- text parsing fallback: Docling and/or unstructured

### Storage
- Postgres for relational data
- Qdrant or pgvector for vectors
- object storage/local storage for page images and artifacts

### Forecasting
- XGBoost for regression
- Prophet or statsmodels for time-series baseline

### Evals / observability
- RAGAS or DeepEval
- Langfuse or Arize Phoenix
- GitHub Actions for eval gate

## Non-functional requirements
- modular codebase,
- clean repo structure,
- strong typing,
- test coverage for critical paths,
- env-driven configuration,
- no hardcoded credentials,
- deterministic evaluation scripts where possible,
- clear README and architecture docs.

## Mandatory engineering rules
1. Do not invent accuracy metrics.
2. Do not invent financial values.
3. Do not claim verification if a claim was not actually verified.
4. All numeric answers must include evidence references.
5. All final answers must include citations.
6. The critic/verifier must run before final answer emission.
7. Log every graph node execution.
8. Fail safely when retrieval confidence is too low.
9. Respect SEC fair-access patterns.
10. Prefer explicit uncertainty over polished hallucination.

## MVP acceptance criteria
The app is complete when all of the following are true:
- I can ingest real 10-K/10-Q filings for at least a few public companies.
- I can ask narrative questions and receive cited answers.
- I can ask numeric questions and the system verifies figures before answering.
- The app retrieves both text and page-image evidence.
- The multi-agent graph executes end-to-end.
- Confidence scoring and verification summary appear in the UI.
- Eval suite runs locally and in CI.
- Observability traces are visible.
- The repo is portfolio-ready and documented.

## Deliverables
Generate:
1. complete codebase,
2. docker setup,
3. sample env file,
4. seed scripts,
5. evaluation harness,
6. test suite,
7. architecture diagram,
8. README with setup + demo instructions,
9. the following docs:
   - PRD.md
   - tech-spec.md
   - appflow.md
   - design.md
   - tracker.md
   - rules.md
   - implementation.md
   - schema.md

## Desired repository quality
Make this feel like a serious engineering portfolio artifact:
- production-like structure,
- realistic but achievable MVP scope,
- thoughtful tradeoffs,
- clear TODOs for stretch features such as MCP server support.

## Stretch goal
If time permits, expose retrieval and verification tools via MCP so external clients can call FilingLens capabilities programmatically.

Now produce the project structure, implementation plan, and all required documentation first, then the code scaffolding.
