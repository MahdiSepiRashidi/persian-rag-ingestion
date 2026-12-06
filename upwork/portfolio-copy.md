# Upwork Portfolio Entry — Persian RAG Ingestion

## Suggested title

Persian RAG Ingestion: OCR, Hybrid Search & Cited Answers

## 1. Project description (521 / 600 characters)

Goal: make Persian textbooks searchable and answerable with citations. I built a FastAPI ingestion + RAG API that splits PDFs, Office files, and scans into pages, extracts Persian text with a vision model, semantically chunks it, and indexes it in Weaviate for tenant-scoped hybrid search with Cohere reranking. Impact: 19/20 Persian queries hit the correct page in the top 3, with ~1.0s median retrieval latency. Production-style build: hexagonal architecture, job tracking, rate limiting, tests, CI, and Docker Compose.

## 2. Skills and deliverables

Skills (priority order, first 5 are the strongest fit):

1. Retrieval-Augmented Generation (RAG)
2. Python
3. FastAPI
4. Vector Database
5. Weaviate
6. OCR
7. Generative AI
8. Large Language Models (LLMs)
9. API Development
10. Docker

Deliverables:

- RAG API (upload, ingest, job status, answer, delete)
- Document ingestion pipeline for PDF, DOCX, XLSX, and images
- Persian OCR / page understanding with a vision model
- Semantic chunking and multilingual embeddings
- Hybrid vector search with Cohere reranking
- Multi-tenant storage (MinIO buckets, Weaviate tenants)
- Evaluation harness and retrieval report (hit@3, latency)
- Docker Compose setup, unit tests, and CI
- Architecture and evaluation documentation

## 3. Thumbnail

- File: `upwork/persian-rag-ingestion-thumbnail.png`
- Size: 1000 x 750 px (4:3, Upwork's recommended portfolio thumbnail ratio)
- Format: PNG, 81 KB (under the 5 MB limit)
- Content: project title, pipeline, headline metrics, and tech stack
