"""Rebuild the `evaluation` tenant from a local corpus directory.

The evaluation corpus is not distributed with this repository. Point
``EVALUATION_CORPUS_DIR`` at a directory containing the same five Persian
textbook PDFs and run this script to upload and ingest them through the normal
pipeline. It requires Docker services and the Google AI, Hugging Face, and
Cohere keys used by the app.

After ingestion, run ``evaluation/evaluate.py`` to measure hit@3. Note that page
IDs are generated per ingestion run, so a regenerated corpus will not match the
IDs stored in the committed ``evaluation_report.csv``; re-measure the numbers
against the regenerated data instead.
"""

import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import dotenv  # noqa: E402

from dependencies import (  # noqa: E402
    get_ingest_document,
    get_ingestion_job_repo,
    get_post_object,
)
from src.application.dtos import IngestObjectDTO  # noqa: E402
from src.domain.entity.object import Object  # noqa: E402
from src.domain.value_object.object_type import ObjectType  # noqa: E402
from src.infrastructure.database.weaviate.client import get_weaviate_client  # noqa: E402
from src.infrastructure.database.weaviate.migration import ensure_schema  # noqa: E402

TENANT = "evaluation"


def main() -> None:
    dotenv.load_dotenv()

    corpus_dir = os.getenv("EVALUATION_CORPUS_DIR")
    if not corpus_dir:
        raise SystemExit("Set EVALUATION_CORPUS_DIR to the directory containing the corpus PDFs.")
    corpus_path = Path(corpus_dir)
    pdf_paths = sorted(corpus_path.glob("*.pdf"))
    if not pdf_paths:
        raise SystemExit(f"No PDFs found in {corpus_path}")

    client = get_weaviate_client()
    ensure_schema(client)
    get_ingestion_job_repo().fail_all_in_progress()

    post_object = get_post_object()
    ingest_document = get_ingest_document()

    for pdf_path in pdf_paths:
        data = pdf_path.read_bytes()
        document = Object(
            organization_id=TENANT,
            object_name=pdf_path.name,
            data=data,
            object_type=ObjectType.PDF,
            length=len(data),
        )
        response = post_object.post(document)
        dto = IngestObjectDTO(organization_id=TENANT, object_id=response.object_id)
        job = ingest_document.create_job(dto)
        ingest_document.execute(dto, job)
        print(f"Ingested {pdf_path.name} (object_id={response.object_id})")


if __name__ == "__main__":
    main()
