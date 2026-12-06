# Persian RAG Ingestion

[![CI](https://github.com/MahdiSepiRashidi/persian-rag-ingestion/actions/workflows/ci.yml/badge.svg)](https://github.com/MahdiSepiRashidi/persian-rag-ingestion/actions/workflows/ci.yml)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.120+-009688.svg)](https://fastapi.tiangolo.com/)
[![Weaviate](https://img.shields.io/badge/Weaviate-1.33-00A98F.svg)](https://weaviate.io/)
[![MinIO](https://img.shields.io/badge/MinIO-object%20storage-C72E49.svg)](https://min.io/)

A production-style document ingestion and retrieval-augmented generation API for
Persian PDFs, Office files, and images.

## What it does

Upload a document, split it into pages, extract structured Persian text with a
vision model, semantically chunk it, index it, and answer questions with cited
source pages.

The pipeline handles the parts that are genuinely hard for Persian documents:
right-to-left layout, scanned pages, mixed tables and figures, and OCR noise.
Page understanding and retrieval are evaluated separately from answer
generation.

## Results

- **19/20 queries hit in the top 3** (hit@3) across 20 Persian queries over five
  textbooks.
- **Median retrieval latency ~1.0 s**; mean ~2.07 s (local Weaviate, hybrid
  search + Cohere rerank). The mean is skewed by two slow outliers.

The evaluation corpus is not redistributed. See
[docs/evaluation.md](docs/evaluation.md) for the dataset, metric definition,
caveats, and reproduction steps.

## Why Persian documents are hard

- Text is right-to-left and often extracted in visual order rather than reading
  order.
- Textbooks mix paragraphs, tables, figures, and formulas on one page.
- Scanned pages need OCR, and OCR noise propagates into retrieval.
- Tokenization and chunking behave differently from English.

This project treats a page as the unit of extraction: each page is rendered to
its own PDF, understood by a vision model, and then chunked and indexed.

## Architecture

```mermaid
flowchart LR
    Client -->|upload| API[FastAPI]
    API --> MinIO[(MinIO)]
    API -->|create job| Job[IngestionJob]
    Job --> Extract[Page extraction]
    Extract --> OCR[Gemma 3 27B OCR]
    OCR --> Chunk[Semantic chunker]
    Chunk --> Weaviate[(Weaviate)]
    Client -->|query| API
    API --> Hybrid[Hybrid search + Cohere rerank]
    Hybrid --> Weaviate
    Hybrid --> Answer[Gemma 3 27B answer]
    Answer --> API
```

```mermaid
flowchart TB
    subgraph Presentation
        Routers[FastAPI routers]
    end
    subgraph Application
        UseCases[Use cases and DTOs]
    end
    subgraph Domain
        Entities[Object, Page, IngestionJob]
        Ports[Repository ports]
        Services[Ingestion and answer services]
    end
    subgraph Infrastructure
        MinIOAdapter[MinIO adapters]
        WeaviateAdapter[Weaviate adapters]
        GenAI[Google Gen AI adapters]
        Parsers[PDF, DOCX, XLSX, image parsers]
    end
    Routers --> UseCases
    UseCases --> Entities
    UseCases --> Ports
    Ports -.implemented by.-> MinIOAdapter
    Ports -.implemented by.-> WeaviateAdapter
    Services -.implemented by.-> GenAI
    Services -.implemented by.-> Parsers
```

```mermaid
sequenceDiagram
    participant C as Client
    participant A as API
    participant M as MinIO
    participant J as IngestionJob
    participant G as Gemma
    participant W as Weaviate
    C->>A: POST /object
    A->>M: store document bytes
    A-->>C: object_id
    C->>A: POST /ingest
    A->>J: create job (in progress)
    A-->>C: job_id
    A->>M: load document
    A->>G: OCR each page
    G-->>A: page text
    A->>M: store page objects
    A->>W: insert chunks (tenant = org)
    A->>J: mark done
    C->>A: GET /ingest/{job_id}
    A-->>C: job status
```

```mermaid
sequenceDiagram
    participant C as Client
    participant A as API
    participant W as Weaviate
    participant G as Gemma
    C->>A: GET /answer?organization_id&query
    A->>W: hybrid search + Cohere rerank
    W-->>A: top 3 pages
    A->>A: hydrate page bytes from MinIO
    A->>G: answer with pages
    G-->>A: Farsi answer
    A-->>C: answer + page IDs
```

## Tech stack

| Area | Choice |
|---|---|
| Runtime | Python 3.13, FastAPI, Pydantic, uvicorn |
| Ingestion | PyPDF2 page splitting, openpyxl, pandas, Pillow, LibreOffice for DOCX |
| Page understanding | Google Gen AI, Gemma 3 27B vision |
| Chunking | LangChain `SemanticChunker` with multilingual MiniLM |
| Storage | MinIO buckets per organization |
| Retrieval | Weaviate 1.33, hybrid search, `text2vec-huggingface`, `reranker-cohere` |
| Tooling | Docker Compose, uv, pytest, ruff |

## Quickstart

Prerequisites:

- Python 3.13 and [uv](https://docs.astral.sh/uv/)
- Docker Desktop
- LibreOffice if you want to ingest DOCX files
- Google AI, Hugging Face, and Cohere API keys

```bash
cp .env.example .env        # PowerShell: Copy-Item .env.example .env
# fill in the keys in .env

docker compose up -d
uv sync
uv run main.py
```

The API and Swagger UI are at <http://localhost:8000/docs>.

Notes:

- The first run downloads the multilingual embedding model (~500 MB).
- Ingestion runs as an in-process FastAPI `BackgroundTasks` job. Poll
  `GET /ingest/{job_id}` for status.
- Unit tests: `uv run pytest tests/unit`. Integration tests require Docker
  services and API keys and are skipped by default.

## API examples

Upload a document:

```bash
curl -X POST http://localhost:8000/object \
  -F "organization_id=demo" \
  -F "file=@document.pdf"
```

```json
{
  "status": "uploaded",
  "object_id": "3f2c...",
  "organization_id": "demo",
  "presigned_url": "http://localhost:9000/...",
  "object_name": "document.pdf"
}
```

Start ingestion:

```bash
curl -X POST http://localhost:8000/ingest \
  -F "organization_id=demo" \
  -F "object_id=3f2c..."
```

```json
{
  "status": "job listed",
  "object_id": "3f2c...",
  "organization_id": "demo",
  "job_id": "9a1b..."
}
```

Poll the job:

```bash
curl http://localhost:8000/ingest/9a1b...
```

Ask a question:

```bash
curl "http://localhost:8000/answer?organization_id=demo&query=..."
```

```json
{
  "status": "answered",
  "answer": "...",
  "page_list": ["page-id-1", "page-id-2", "page-id-3"]
}
```

Delete a document:

```bash
curl -X DELETE http://localhost:8000/object/demo/3f2c...
```

PowerShell users can call `curl.exe` with the same flags.

## API reference

| Method | Path | Input | Purpose |
|---|---|---|---|
| `POST` | `/object` | multipart `organization_id`, `file` | Upload a document |
| `POST` | `/ingest` | form `organization_id`, `object_id` | Start ingestion, return a job ID |
| `GET` | `/ingest/{job_id}` | path `job_id` | Poll ingestion status |
| `GET` | `/answer` | query `organization_id`, `query` | Answer with cited pages |
| `DELETE` | `/object/{organization_id}/{object_id}` | path params | Delete a document and its pages |

## Project layout

```text
src/
  domain/          entities, value objects, ports, domain services
  application/     use cases and DTOs
  infrastructure/  MinIO, Weaviate, Gen AI, and page-service adapters
  presentation/    FastAPI routers
tests/
  unit/            fast tests, no Docker or API keys
  integration/     Docker services and real API keys
experiments/       historical parser bake-off (not in CI)
evaluation/        dataset, report, and evaluation scripts
docs/              architecture, evaluation, roadmap
```

## Design decisions

- **Hexagonal architecture.** The domain layer has no framework imports; use
  cases depend on ports; infrastructure provides adapters.
- **Page-level extraction.** Each page is isolated so one bad page fails
  predictably and OCR can run in parallel.
- **Rate limiting.** A token bucket limits OCR to 15 pages per minute, with
  exponential backoff on retries.
- **Idempotent ingestion.** A document already marked `OBJECT_PERSISTED` is not
  ingested again.
- **Job tracking.** Every ingestion creates an `IngestionJob`, and stale
  in-progress jobs are failed on startup.
- **Multi-tenancy.** One MinIO bucket and one Weaviate tenant per organization.
- **Hybrid retrieval.** Weaviate hybrid search (`alpha=0.5`) with multilingual
  MiniLM embeddings and Cohere reranking; the top three pages are sent to the
  answer model.
- **Evaluation-first.** Retrieval accuracy was measured from the start; the
  commit history records iterations from a 50% baseline to 75% after adding the
  reranker and 95% (19/20) after further retrieval tuning.

## Limitations and roadmap

- No authentication; `organization_id` is trusted input.
- Ingestion uses in-process background tasks, not a durable queue.
- Depends on external Google, Hugging Face, and Cohere APIs.
- The multilingual embedding model is loaded twice: by Weaviate's vectorizer and
  by the in-process semantic chunker.
- CSV support exists in the enum but is not wired end to end.
- DOCX ingestion requires LibreOffice.
- Integration tests need Docker services and keys; CI covers unit tests only.

Planned work includes a durable ingestion queue, auth, per-tenant rate limits,
result de-duplication, webhook ingestion, and a Docker image for the API. See
[docs/roadmap.md](docs/roadmap.md).

## About

Hand-built end-to-end portfolio project covering architecture, ingestion,
retrieval, evaluation, and backend engineering.

GitHub: <https://github.com/MahdiSepiRashidi>

## License

No license is granted. The source is published for portfolio review; contact me
via GitHub for commercial use.
