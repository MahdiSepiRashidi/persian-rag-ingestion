from src.domain.service.page_service import PageService
from src.domain.value_object.object_type import ObjectType


class PageServiceFactory:
    def create(self, file_type: ObjectType) -> PageService:
        pass
