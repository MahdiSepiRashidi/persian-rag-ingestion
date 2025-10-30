from fastapi import APIRouter, Form, Depends
from src.application.use_cases.retrieve_content import RetrieveContent
from src.application.dtos import RetrieveContentDTO


router = APIRouter()

@router.post("/retrieve")
async def retrieve_content(
    organization_id: str = Form(...),
        query: str = Form(...),
    #retrieve_content: RetrieveContent = Depends()
):

    dto = RetrieveContentDTO(
        organization_id=organization_id,
        query=query
    )

    # 3. Execute use case
    #content_list = retrieve_chunks.execute(dto)

    return {"status": "success", "content_list": content_list}