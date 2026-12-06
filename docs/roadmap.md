# Roadmap

Curated from the project's internal notes, without stack traces or scratch
notes.

## Ingestion

- Move ingestion off in-process `BackgroundTasks` to a durable queue with
  producer/consumer workers and retries.
- Add webhook/event output when an ingestion job reaches `DONE` or `FAILED`.
- Add integration coverage for the failure paths (page persistence failure,
  vector persistence failure, partial cleanup).
- Validate uploads early: reject unsupported MIME types with a clear `4xx`, and
  finish wiring the CSV path.

## Retrieval and generation

- Use a single local embedding model for both the Weaviate vectorizer and
  `SemanticChunker`. Today the model is loaded twice: server-side through
  `text2vec-huggingface` and client-side through `HuggingFaceEmbeddings`.
- Add retries and observability around Cohere rerank calls; transient network
  failures currently surface as query errors.
- De-duplicate retrieved page hits before sending them to the answer model.
- Evaluate a local reranker to reduce external API dependencies.

## Platform

- Add authentication and authorization; `organization_id` is trusted input
  today.
- Add per-tenant rate limits and quotas.
- Add a Docker image for the API alongside the Weaviate/MinIO compose stack.
- Add structured logging, metrics, and tracing.
- Add a seeded, reproducible evaluation harness so page IDs survive re-ingestion.
