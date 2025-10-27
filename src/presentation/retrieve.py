from fastapi import APIRouter, Form, Depends
from src.application.use_cases.retrieve_chunks import RetrieveChunks
from src.application.dtos import RetrieveChunksDTO


router = APIRouter()

@router.post("/retrieve")
async def retrieve_chunks(
    organization_id: str = Form(...),
    department: str | None = Form(None),
    query: str = Form(...),
    retrieve_chunks: RetrieveChunks = Depends()
):

    dto = RetrieveChunksDTO(
        organization_id=organization_id,
        department=department,
        query=query
    )

    # 3. Execute use case
    chunks = retrieve_chunks.execute(dto)

    return {"status": "success", "chunks": chunks}