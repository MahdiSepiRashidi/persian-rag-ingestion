from fastapi import APIRouter, Form, Depends
from src.application.use_cases.answer import Answer
from src.application.dtos import AnswerDTO
from dependencies import get_answer_use_case
from src.application.dtos import AnswerResponse


router = APIRouter()

@router.post("/answer", response_model=AnswerResponse)
async def answer(
    organization_id: str = Form(...),
    query: str = Form(...),
    answer: Answer = Depends(get_answer_use_case)
):

    dto = AnswerDTO(
        organization_id=organization_id,
        query=query
    )

    # 3. Execute use case
    answer_response = answer.execute(dto)

    return answer_response