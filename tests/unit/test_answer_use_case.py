from typing import List

from src.application.dtos import AnswerDTO, AnswerResponse
from src.application.use_cases.answer import Answer
from src.domain.entity.page import Page
from src.domain.service.answer_service import AnswerService
from src.domain.value_object.object_type import ObjectType


class FakeVectorRepository:
    def __init__(self, pages):
        self.pages = pages
        self.queries = []

    def get_by_query(self, organization_id, query) -> List[Page]:
        self.queries.append((organization_id, query))
        return self.pages


class FakeObjectRepository:
    def __init__(self):
        self.requested = []

    def get_object_by_id(self, organization_id, object_id) -> bytes:
        self.requested.append((organization_id, object_id))
        return b"page-bytes"


class FakeAnswerService(AnswerService):
    def __init__(self):
        self.calls = []

    def get_answer(self, pages: List[Page], query: str) -> str:
        self.calls.append((pages, query))
        return "the answer"


def make_page(page_id: str) -> Page:
    return Page(
        object_id=page_id,
        document_id="doc",
        pagenum=1,
        object_type=ObjectType.PDF,
        data=None,
        text="chunk text",
    )


def test_execute_hydrates_pages_and_builds_response():
    pages = [make_page("page-1"), make_page("page-2")]
    vector_repo = FakeVectorRepository(pages)
    object_repo = FakeObjectRepository()
    answer_service = FakeAnswerService()
    use_case = Answer(vector_repo, answer_service, object_repo)

    response = use_case.execute(AnswerDTO(organization_id="org", query="question"))

    assert isinstance(response, AnswerResponse)
    assert response.status == "answered"
    assert response.answer == "the answer"
    assert response.page_list == ["page-1", "page-2"]
    assert vector_repo.queries == [("org", "question")]
    assert object_repo.requested == [("org", "page-1"), ("org", "page-2")]
    assert all(page.data == b"page-bytes" for page in pages)
