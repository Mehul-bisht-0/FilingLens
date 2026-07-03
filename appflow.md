# FilingLens Application Flow

## User Interaction Flow

1. **User selects company and filing**
   - User searches for a company by ticker or name
   - User selects a 10-K or 10-Q filing from the list

2. **User submits a query**
   - User enters a natural language question in the chat interface
   - Query is sent to the backend API

3. **Backend processes query**
   a. **Router Agent**: Classifies query type (narrative, numeric, comparative, forecasting)
   b. **Retrieval Node**: 
      - Fetches relevant text chunks from Qdrant
      - Fetches relevant page images from Qdrant
      - Reranks evidence across modalities
   c. **Specialist Agents**:
      - Analyst Agent: Drafts narrative answer from evidence
      - Forecaster Agent: Analyzes trends if applicable
   d. **Critic Agent**: 
      - Detects numeric claims in draft answers
      - Verifies against structured XBRL/company-facts data
      - Produces verification summary
   e. **Synthesizer Agent**:
      - Merges approved outputs
      - Attaches citations
      - Computes confidence score
      - Composes final answer

4. **Answer is returned to UI**
   - Answer text with citations
   - Confidence score
   - Verification badge
   - Supporting evidence (text chunks and page images)
   - Trace information (for dev mode)

## Ingestion Flow

1. **User initiates ingestion**
   - Provides company CIK or ticker
   - Specifies filing type (10-K/10-Q)

2. **System fetches filing data**
   - Calls SEC EDGAR API to get filing metadata
   - Downloads filing HTML/text
   - Downloads structured XBRL/company-facts data
   - Extracts page images if available

3. **System processes filing**
   - Extracts and chunks text
   - Generates embeddings for text chunks
   - Generates embeddings for page images
   - Stores metadata in PostgreSQL
   - Stores vectors in Qdrant

4. **Filing is ready for querying**
