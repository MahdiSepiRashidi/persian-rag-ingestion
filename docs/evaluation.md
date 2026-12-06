# Retrieval evaluation

## Result

- **19 of 20 queries** returned the expected page in the top 3 (**hit@3 = 95%**).
- **Mean retrieval latency:** ~2.07 s.
- **Median retrieval latency:** ~1.0 s.

The mean is pulled up by two outliers (8.06 s and 9.70 s), so the median is the
more representative headline number. Latency covers the Weaviate hybrid query
plus Cohere reranking, measured against a local Weaviate instance.

The one miss was the query `تغییرات جهان اجتماعی چند نوع است و چگونه است؟`.

## Dataset

- 20 Persian queries across five textbooks: economics, philosophy, sociology,
  history, and biology.
- Each row stores `query` and the expected `page_id`.
- The corpus PDFs are **not redistributed** with this repository. The committed
  `evaluation_report.csv` is a historical snapshot of one run.

## Metric

`hit@3` means the expected `page_id` appears in the first three retrieved
results. Retrieval fetches up to 25 candidates (`limit=25`), reranks them, and
the use case keeps the top three.

## Caveats

- **Small sample.** 20 queries is enough to catch regressions, not enough to
  claim a general accuracy rate. Report it as "19/20 in the top 3", not as
  "95% accurate" without context.
- **Duplicate hits.** Vectors are inserted per chunk while the stored
  `object_id` is the page ID, and results are not de-duplicated. A page can
  therefore appear more than once in the top 3.
- **Page IDs are per ingestion run.** Page IDs are generated when the corpus is
  ingested, so re-ingesting produces new IDs and the committed dataset no longer
  matches. Re-measure against regenerated data.
- **External dependencies.** Retrieval needs Weaviate with the
  `text2vec-huggingface` and `reranker-cohere` modules, plus Hugging Face and
  Cohere keys. Cohere rate limits can cause transient failures.

## Reproduction

1. Start Docker services: `docker compose up -d`.
2. Put the same five PDFs in a local directory and set
   `EVALUATION_CORPUS_DIR` to it.
3. Rebuild the `evaluation` tenant:

   ```bash
   uv run python evaluation/ingest_corpus.py
   ```

   This uploads each PDF and runs the normal ingestion pipeline. It is slow and
   consumes vision-model quota.
4. Run the evaluation:

   ```bash
   uv run python evaluation/evaluate.py --throttle-seconds 60
   ```

   `--throttle-seconds` controls the pause after every five queries (default
   `60`, or `EVALUATION_THROTTLE_SECONDS`). Set it to `0` if your quotas allow
   unthrottled runs.

The script writes `evaluation/evaluation_report.csv` relative to itself.
