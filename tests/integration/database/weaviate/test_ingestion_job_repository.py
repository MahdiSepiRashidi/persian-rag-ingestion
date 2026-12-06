import pytest

from src.domain.value_object.ingestion_job_status import IngestionJobStatus

pytestmark = pytest.mark.integration


def test_ingestion_job(weaviate_ingestion_job_repository, ingestion_job):
    job = weaviate_ingestion_job_repository.create(ingestion_job.object_id)

    assert job.object_id == ingestion_job.object_id
    assert job.status == ingestion_job.status

    got_job = weaviate_ingestion_job_repository.get(job.job_id)

    assert got_job
    assert got_job.job_id == job.job_id

    weaviate_ingestion_job_repository.update(
        job.job_id, IngestionJobStatus.IN_PROGRESS, "In progress"
    )
    updated_job = weaviate_ingestion_job_repository.get(job.job_id)
    assert updated_job.status == IngestionJobStatus.IN_PROGRESS
