# FilingLens Database Schema

## PostgreSQL Schema

### companies
| Column | Type | Constraints |
|--------|------|-------------|
| id | UUID | PK |
| cik | VARCHAR(20) | Unique, not null |
| ticker | VARCHAR(10) | Unique, not null |
| name | VARCHAR(255) | Not null |
| created_at | TIMESTAMP | Default now() |
| updated_at | TIMESTAMP | Default now() |

### filings
| Column | Type | Constraints |
|--------|------|-------------|
| id | UUID | PK |
| company_id | UUID | FK -> companies.id |
| accession_number | VARCHAR(50) | Unique, not null |
| filing_type | VARCHAR(10) | Not null (10-K/10-Q) |
| filing_date | DATE | Not null |
| report_date | DATE | Not null |
| edgar_url | VARCHAR(500) | Not null |
| created_at | TIMESTAMP | Default now() |

### text_chunks
| Column | Type | Constraints |
|--------|------|-------------|
| id | UUID | PK |
| filing_id | UUID | FK -> filings.id |
| chunk_index | INTEGER | Not null |
| content | TEXT | Not null |
| section | VARCHAR(255) | |
| page_number | INTEGER | |
| created_at | TIMESTAMP | Default now() |

### page_images
| Column | Type | Constraints |
|--------|------|-------------|
| id | UUID | PK |
| filing_id | UUID | FK -> filings.id |
| page_number | INTEGER | Not null |
| image_url | VARCHAR(500) | |
| image_path | VARCHAR(500) | |
| created_at | TIMESTAMP | Default now() |

### company_facts
| Column | Type | Constraints |
|--------|------|-------------|
| id | UUID | PK |
| company_id | UUID | FK -> companies.id |
| fact_name | VARCHAR(255) | Not null |
| fact_value | NUMERIC | Not null |
| unit | VARCHAR(50) | Not null |
| period_start | DATE | |
| period_end | DATE | Not null |
| created_at | TIMESTAMP | Default now() |

### queries
| Column | Type | Constraints |
|--------|------|-------------|
| id | UUID | PK |
| request_id | VARCHAR(100) | Unique, not null |
| filing_id | UUID | FK -> filings.id |
| query_text | TEXT | Not null |
| query_type | VARCHAR(50) | |
| created_at | TIMESTAMP | Default now() |

### query_results
| Column | Type | Constraints |
|--------|------|-------------|
| id | UUID | PK |
| query_id | UUID | FK -> queries.id |
| answer_text | TEXT | Not null |
| confidence_score | FLOAT | |
| verification_status | VARCHAR(50) | |
| created_at | TIMESTAMP | Default now() |

## Qdrant Collections

### text_chunks
- Vector dimension: 1024 (BGE-large)
- Payload: filing_id, chunk_index, section, page_number, content

### page_images
- Vector dimension: 1280 (ColQwen2)
- Payload: filing_id, page_number, image_url, image_path
