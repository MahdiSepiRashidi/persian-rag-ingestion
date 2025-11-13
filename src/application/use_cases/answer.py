from src.domain.port.vector_repository import VectorRepository
from src.domain.entity.page import Page
from typing import List
from src.domain.service.answer_service import AnswerService
from src.application.dtos import AnswerDTO
from src.domain.port.object_repository import ObjectRepository
class Answer:
    def __init__(self, repo: VectorRepository, answer_service: AnswerService, object_repo: ObjectRepository):
        self.repo = repo
        self.answer_service = answer_service
        self.object_repo = object_repo    
    def execute(self, dto: AnswerDTO) -> List[Page]:
        pages = self.repo.get_by_query(dto.organization_id, dto.query)
        for page in pages:
            page.data = self.object_repo.get_object_by_id(dto.organization_id, page.object_id, )
        answer = self.answer_service.get_answer(pages, dto.query)
        return answer
        