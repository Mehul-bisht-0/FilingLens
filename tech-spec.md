# FilingLens Technical Specification

## 1. Architecture Overview
FilingLens is a modular, agentic multimodal RAG system with the following components:
- **Backend**: FastAPI
- **Frontend**: React
- **Database**: PostgreSQL (relational data) + Qdrant (vector storage)
- **Orchestration**: LangGraph
- **Observability**: Langfuse
- **Evaluation**: RAGAS

## 2. System Architecture Diagram

```
┌─────────────────┐
│   React UI      │
└────────┬────────┘
         │
┌────────▼────────┐
│   FastAPI       │
│   Backend       │
└────────┬────────┘
         │
    ┌────┴─────┐
    │          │
┌───▼───┐  ┌───▼───┐
│Postgres│  │Qdrant │
└───────┘  └───────┘
    │
┌───▼────────────┐
│  LangGraph     │
│  Multi-Agent   │
│  Workflow      │
└────────────────┘
    │
┌───▼────────────┐
│  SEC EDGAR     │
│  Ingestion     │
└────────────────┘
```

## 3. Core Modules

### 3.1 Ingestion Module
- **Purpose**: Fetch and process SEC 10-K/10-Q filings
- **APIs Used**: SEC EDGAR REST API, SEC Company Facts API
- **Libraries**: httpx, beautifulsoup4, docling

### 3.2 Retrieval Module
- **Text Embeddings**: BGE-large-v1.5
- **Multimodal Embeddings**: ColQwen2
- **Reranker**: CrossEncoder (ms-marco-MiniLM-L-6-v2)
- **Vector DB**: Qdrant

### 3.3 Agent Workflow (LangGraph)
- **Router Agent**: Classifies query type
- **Retrieval Node**: Fetches multimodal evidence
- **Analyst Agent**: Synthesizes narrative answers
- **Forecaster Agent**: Analyzes trends (Prophet/XGBoost)
- **Critic Agent**: Verifies numeric claims
- **Synthesizer Agent**: Composes final answer

### 3.4 Verification Module
- Cross-checks numeric claims against structured XBRL data
- Provides verification status: Verified/Partially Verified/Unverified/Contradicted

## 4. Data Models
See schema.md for complete database schema.

## 5. API Endpoints
- `POST /api/ingest`: Ingest a filing
- `GET /api/companies`: List available companies
- `GET /api/filings/:companyId`: List filings for a company
- `POST /api/query`: Submit a query
- `GET /api/trace/:requestId`: Get trace for a request

## 6. Deployment
- Docker Compose for local development
- Render/Fly.io for production deployment
