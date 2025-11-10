from src.domain.service.page_service import PageService
from src.domain.value_object.file_type import FileType
from src.domain.factory.page_service_factory import PageServiceFactory
from src.infrastructure.service.page_service.pdf_page_service import PdfPageService

from src.infrastructure.service.page_service.docx_page_service import DocxPageService
from src.infrastructure.service.page_service.image_page_service import ImagePageService
class PageExtractorFactoryImpl(PageServiceFactory):
    def create(self, file_type: FileType) -> PageService:
        if file_type == FileType.PDF:
            return PdfPageService()
        elif file_type == FileType.DOCX:
            return DocxPageService()
        elif file_type in [FileType.PNG, FileType.JPG, FileType.JPEG]:
            return ImagePageService()
        else:
            raise ValueError(f"Unsupported file type: {file_type}")