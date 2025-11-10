from src.domain.service.page_service import PageService
from src.domain.value_object.file_type import FileType

class PageServiceFactory:
    def create(self, file_type: FileType) -> PageService:
        pass