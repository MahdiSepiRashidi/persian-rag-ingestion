from abc import ABC, abstractmethod
from typing import List

from src.domain.entity.page import Page


class AnswerService(ABC):
    def __init__(self):
        pass

    @abstractmethod
    def get_answer(self, pages: List[Page], query: str) -> str:
        pass
