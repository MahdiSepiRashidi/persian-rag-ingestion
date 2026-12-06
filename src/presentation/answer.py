from fastapi import APIRouter, Depends, Query

from dependencies import get_answer_use_case
from src.application.dtos import AnswerDTO, AnswerResponse
from src.application.use_cases.answer import Answer

router = APIRouter()


@router.get("/answer", response_model=AnswerResponse)
async def answer(
    organization_id: str = Query(...),
    query: str = Query(...),
    answer: Answer = Depends(get_answer_use_case),
):

    dto = AnswerDTO(organization_id=organization_id, query=query)

    # 3. Execute use case
    answer_response = answer.execute(dto)

    return answer_response
