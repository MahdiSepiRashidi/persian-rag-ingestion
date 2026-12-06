# src/interfaces/api/upload.py
import logging
from pprint import pprint

from fastapi import APIRouter, BackgroundTasks, Depends, Form, HTTPException

from dependencies import get_ingest_document, get_ingestion_job_repo
from src.application.dtos import IngestObjectDTO, IngestObjectResponse
from src.application.use_cases.ingest_document import IngestDocument
from src.domain.entity.ingestion_job import IngestionJob
from src.domain.exception import ObjectNotFound, OrganizationNotFound
from src.domain.port.ingestion_job_repository import IngestionJobRepository

router = APIRouter()


@router.post("/ingest", response_model=IngestObjectResponse)
async def upload_document(
    background_tasks: BackgroundTasks,
    organization_id: str = Form(...),
    object_id: str = Form(...),
    ingest_document: IngestDocument = Depends(get_ingest_document),
):
    # 2. Build DTO
    dto = IngestObjectDTO(
        organization_id=organization_id,
        object_id=object_id,
    )
    logging.debug(
        f"file fetched through api successfully:\n {pprint(dto.model_dump(exclude={'file_bytes'}))}\n"
    )

    # 3. Execute use case
    try:
        job = ingest_document.create_job(dto)
        background_tasks.add_task(ingest_document.execute, dto, job)
    except ObjectNotFound:
        raise HTTPException(status_code=404, detail=f"Object not found. id: {dto.object_id}")
    except OrganizationNotFound:
        raise HTTPException(
            status_code=404, detail=f"Organization not found. id: {dto.organization_id}"
        )
    resp = IngestObjectResponse(
        status="job listed",
        object_id=dto.object_id,
        organization_id=dto.organization_id,
        job_id=job.job_id,
    )

    return resp


@router.get("/ingest/{job_id}", response_model=IngestionJob)
async def get_ingest_status(
    job_id: str, ingestion_job_repo: IngestionJobRepository = Depends(get_ingestion_job_repo)
):
    job = ingestion_job_repo.get(job_id)
    return job
