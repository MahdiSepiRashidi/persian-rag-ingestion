# Architecture

## Overview

The service is a Persian-first document ingestion and retrieval-augmented
generation API. It accepts PDF, DOCX, XLSX, CSV (partially wired), and image
uploads, extracts page-level content with a vision model, chunks and indexes the
text, and answers questions with cited source pages.

The code follows a hexagonal (ports and adapters) layout:

```text
src/
  presentation/    FastAPI routers and request/response wiring
  application/     use cases and DTOs
  domain/          entities, value objects, ports, domain services
  infrastructure/  MinIO, Weaviate, Google Gen AI, and page-service adapters
```

The domain layer has no framework imports. Application use cases depend only on
domain ports; infrastructure implements those ports.

## Layer responsibilities

| Layer | Responsibility | Examples |
|---|---|---|
| Presentation | HTTP contract, dependency injection, error mapping | `src/presentation/{object,ingest,answer}.py` |
| Application | Orchestration, transaction boundaries, DTO assembly | `PostObject`, `IngestDocument`, `Answer`, `DeleteObject` |
| Domain | Business rules and data model, storage-agnostic | `Object`, `Page`, `IngestionJob`, `IngestionService`, `AnswerService` |
| Infrastructure | External systems and vendor SDKs | `MinioObjectRepository`, `WeaviateVectorPageRepository`, `PdfPageService`, `GemmaAnswerService` |

## Data model

- **Organization** — a tenant. Materialized as a MinIO bucket and a Weaviate
  tenant named `org_<organization_id>`. `organization_id` is trusted input; there
  is no authentication yet.
- **Object** — an uploaded document or a derived page. Fields: `object_id`,
  `organization_id`, `object_name`, `object_type`, `data`, `length`,
  `parent_object_id`, `status` (`DocumentStatus`).
- **Page** — one extracted page. Fields: `object_id`, `document_id`, `pagenum`,
  `object_type`, `data`, `summary`, `text`, `status` (`PageStatus`).
- **IngestionJob** — async job tracking. Fields: `job_id`, `object_id`, `status`
  (`IngestionJobStatus`), `message`.

Document lifecycle:

```text
BYTES_LOADED -> INGESTED -> PAGES_PERSISTED -> OBJECT_PERSISTED
```

Page lifecycle:

```text
BYTES_LOADED -> TEXT_CREATED -> OBJECT_PERSISTED -> VECTOR_PERSISTED
```

## Ingest flow

1. `POST /object` stores the uploaded bytes in the organization's MinIO bucket.
2. `POST /ingest` creates an `IngestionJob` (`IN_PROGRESS`) and schedules the use
   case with FastAPI `BackgroundTasks`.
3. The use case loads the document and returns early if it is already
   `OBJECT_PERSISTED`.
4. `IngestionService` extracts pages and runs OCR in a `ThreadPoolExecutor`.
   Each page is rate limited by a token bucket (15 pages/minute by default).
5. OCR text from adjacent pages is overlapped by up to 100 characters on each
   side, using a snapshot of the original page texts so overlap does not
   compound.
6. Each page is written back to MinIO as a child object with
   `parent_object_id` metadata.
7. Each page is chunked with LangChain `SemanticChunker` and inserted into
   Weaviate under the organization tenant.
8. On success the document becomes `OBJECT_PERSISTED` and the job becomes
   `DONE`. Any failure marks the job `FAILED` and cleans up the partial writes.

On startup, `fail_all_in_progress()` marks jobs left `IN_PROGRESS` by a crash as
`FAILED`.

## Answer flow

1. `GET /answer` validates `organization_id` and `query`.
2. The use case runs a hybrid Weaviate query in the tenant with `alpha=0.5` and
   asks Weaviate to rerank the results with Cohere (`rerank-multilingual-v3.0`).
3. The top three page hits are hydrated with their original bytes from MinIO.
4. `GemmaAnswerService` uploads the pages to Google Gen AI and asks Gemma 3 27B
   to answer in Farsi.
5. The use case returns `AnswerResponse` with the answer text and the cited page
   IDs.

## Multi-tenancy

- MinIO: one bucket per `organization_id`.
- Weaviate: one tenant per organization (`org_<organization_id>`), with
  auto-tenant creation enabled.

Isolation depends entirely on the caller passing a correct `organization_id`.
Adding authentication and authorization is on the roadmap.

## Retrieval configuration

- Named vector `miniLM` using
  `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` through the
  Weaviate `text2vec-huggingface` module.
- Hybrid search with `alpha=0.5`.
- Cohere reranker `rerank-multilingual-v3.0` via the `reranker-cohere` module.
- Query fetches 25 candidates and returns the top three to the answer model.

The same MiniLM model is also loaded in-process for `SemanticChunker`. Removing
that duplication is tracked in `docs/roadmap.md`.

## Failure handling and retries

- Page OCR calls retry three times with exponential backoff.
- A page-level OCR failure fails the whole document and cancels pending futures.
- Partial writes are deleted on failure.
- The ingestion job is always moved to `DONE` or `FAILED`.

Known gaps are documented in `docs/roadmap.md`.
