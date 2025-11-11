from fastapi import APIRouter, Form, Depends
#from src.application.use_cases.retrieve_pages import RetrievePages
from src.application.dtos import RetrievePagesDTO
#from dependencies import get_retrieve_pages


router = APIRouter()

@router.post("/retrieve")
async def retrieve_pages(
    organization_id: str = Form(...),
        query: str = Form(...),
    #retrieve_pages: RetrievePages = Depends(get_retrieve_pages)
):

    dto = RetrievePagesDTO(
        organization_id=organization_id,
        query=query
    )

    # 3. Execute use case
    page_list = retrieve_pages.execute(dto)

    return {"status": "success", "content_list": page_list}