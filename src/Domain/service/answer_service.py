from typing import List
from src.application.dtos import AnswerResponse
from src.domain.entity.page import Page
from abc import ABC, abstractmethod

class AnswerService(ABC):
    def __init__(self):
        pass
    @abstractmethod
    def get_answer(self, pages: List[Page], query: str) -> AnswerResponse:
        pass