# FilingLens Implementation Plan

## Phase 1: Project Setup (Week 1)
- [x] Create repository structure
- [x] Write documentation files
- [ ] Initialize backend with FastAPI
- [ ] Initialize frontend with React
- [ ] Set up Docker Compose
- [ ] Configure environment variables

## Phase 2: Ingestion Module (Week 1-2)
- [ ] Implement SEC EDGAR API client
- [ ] Implement company facts/XBRL fetcher
- [ ] Implement text extraction and chunking
- [ ] Implement page image extraction
- [ ] Build database models (PostgreSQL)
- [ ] Build vector storage integration (Qdrant)

## Phase 3: Retrieval Module (Week 2)
- [ ] Implement text embedding generation
- [ ] Implement multimodal embedding generation
- [ ] Implement hybrid retrieval
- [ ] Implement reranking
- [ ] Test retrieval quality

## Phase 4: Agent Workflow (Week 2-3)
- [ ] Design LangGraph state
- [ ] Implement Router Agent
- [ ] Implement Analyst Agent
- [ ] Implement Forecaster Agent
- [ ] Implement Critic Agent
- [ ] Implement Synthesizer Agent
- [ ] Test end-to-end workflow

## Phase 5: Verification Module (Week 3)
- [ ] Implement numeric claim detection
- [ ] Implement structured data verification
- [ ] Implement verification status tracking
- [ ] Integrate with Critic Agent

## Phase 6: Evaluation & Observability (Week 3-4)
- [ ] Create golden dataset
- [ ] Implement RAGAS evaluation harness
- [ ] Set up Langfuse tracing
- [ ] Implement logging
- [ ] Write unit/integration tests

## Phase 7: Frontend Development (Week 3-4)
- [ ] Build company search UI
- [ ] Build filing selector
- [ ] Build chat interface
- [ ] Build answer display
- [ ] Build evidence panel
- [ ] Implement dev mode drawer

## Phase 8: Deployment & Polish (Week 4)
- [ ] Dockerize all services
- [ ] Write comprehensive README
- [ ] Create demo script
- [ ] Final testing and bug fixes

## Tech Stack Implementation Details

### Backend Dependencies
```txt
fastapi==0.115.0
uvicorn==0.32.0
sqlalchemy==2.0.36
alembic==1.13.3
httpx==0.27.2
langchain==0.3.4
langgraph==0.2.39
langchain-openai==0.2.5
qdrant-client==1.12.1
sentence-transformers==3.2.1
ragas==0.2.10
langfuse==2.68.0
pydantic==2.9.2
python-dotenv==1.0.1
beautifulsoup4==4.12.3
lxml==5.3.0
```

### Frontend Dependencies
```json
{
  "react": "^18.3.1",
  "react-dom": "^18.3.1",
  "react-router-dom": "^6.28.0",
  "axios": "^1.7.9",
  "tailwindcss": "^3.4.15",
  "shadcn-ui": "^0.9.4"
}
```
