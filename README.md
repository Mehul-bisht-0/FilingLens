# FilingLens

Agentic multimodal RAG system for SEC financial filings.

## Overview

FilingLens is a portfolio-grade AI system that demonstrates production-relevant capabilities:
- Multimodal retrieval (text + page images)
- Agent orchestration with LangGraph
- Numeric verification against structured data
- Evaluation harness with RAGAS
- Observability with Langfuse

## Architecture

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

## Getting Started

### Prerequisites

- Docker and Docker Compose
- Python 3.11+ (for local development)
- Node.js 20+ (for frontend development)

### Local Development

1. **Clone the repository**
   ```bash
   git clone <repo-url>
   cd filinglens
   ```

2. **Set up environment variables**
   ```bash
   cd backend
   cp .env.example .env
   # Edit .env with your API keys
   ```

3. **Start the services**
   ```bash
   docker-compose up -d
   ```

4. **Access the application**
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000
   - API docs: http://localhost:8000/docs

### Manual Setup (without Docker)

#### Backend

```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

#### Frontend

```bash
cd frontend
npm install
npm run dev
```

## Project Structure

```
filinglens/
├── backend/
│   ├── app/
│   │   ├── agents/          # LangGraph agents
│   │   ├── api/             # FastAPI routes
│   │   ├── core/            # Core config and utilities
│   │   ├── db/              # Database setup
│   │   ├── ingestion/       # SEC EDGAR ingestion
│   │   ├── models/          # Pydantic schemas and SQLAlchemy models
│   │   ├── retrieval/       # Multimodal retrieval
│   │   └── verification/    # Numeric verification
│   ├── tests/
│   ├── main.py
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── components/      # React components
│   │   ├── pages/           # Page components
│   │   └── services/        # API services
│   └── package.json
├── docker/
├── evals/
├── scripts/
├── PRD.md
├── rules.md
├── tech-spec.md
├── appflow.md
├── design.md
├── implementation.md
├── schema.md
├── tracker.md
└── docker-compose.yml
```

## Key Features

### 1. SEC EDGAR Ingestion
- Fetches 10-K and 10-Q filings
- Retrieves structured XBRL company facts
- Extracts text and page images
- Stores metadata in PostgreSQL

### 2. Multimodal Retrieval
- Text embeddings with BGE-large
- Page image embeddings (placeholder for ColQwen2)
- Hybrid retrieval with reranking
- Vector storage with Qdrant

### 3. Multi-Agent Workflow (LangGraph)
- **Router Agent**: Classifies query type
- **Retrieval Node**: Gathers evidence
- **Analyst Agent**: Synthesizes narrative answers
- **Forecaster Agent**: Analyzes trends
- **Critic Agent**: Verifies numeric claims
- **Synthesizer Agent**: Composes final answer

### 4. Numeric Verification
- Cross-checks against structured XBRL data
- Verification status: Verified / Partially Verified / Unverified / Contradicted

### 5. Evaluation
- Golden dataset of queries
- RAGAS metrics (faithfulness, answer relevancy, context precision)
- Regression testing

### 6. Observability
- Langfuse tracing
- Per-node latency and token usage
- Request tracing by ID

## Documentation

- [PRD.md](./PRD.md) - Product Requirements Document
- [rules.md](./rules.md) - Engineering and content rules
- [tech-spec.md](./tech-spec.md) - Technical specifications
- [appflow.md](./appflow.md) - Application flow
- [design.md](./design.md) - UI/UX design
- [implementation.md](./implementation.md) - Implementation plan
- [schema.md](./schema.md) - Database schema
- [tracker.md](./tracker.md) - Project progress tracker

## Contributing

This is a portfolio project, but suggestions and improvements are welcome!

## License

MIT
