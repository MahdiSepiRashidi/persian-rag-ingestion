from src.domain.service.page_service import PageService
from src.domain.value_object.file_type import FileType
from src.domain.factory.page_service_factory import PageServiceFactory
from src.infrastructure.service.page_service.pdf_page_service import PdfPageService

from src.infrastructure.service.page_service.docx_page_service import DocxPageService
from src.infrastructure.service.page_service.image_page_service import ImagePageService

PDF_PAGE_SERVICE = None
DOCX_PAGE_SERVICE = None
IMAGE_PAGE_SERVICE = None
class PageExtractorFactoryImpl(PageServiceFactory):
    def create(self, file_type: FileType) -> PageService:
        global PDF_PAGE_SERVICE
        global DOCX_PAGE_SERVICE
        global IMAGE_PAGE_SERVICE
        if file_type == FileType.PDF:
            if PDF_PAGE_SERVICE is None:
                PDF_PAGE_SERVICE = PdfPageService()
            return PDF_PAGE_SERVICE
        elif file_type == FileType.DOCX:
            if DOCX_PAGE_SERVICE is None:
                DOCX_PAGE_SERVICE = DocxPageService()
            return DOCX_PAGE_SERVICE
        elif file_type in [FileType.PNG, FileType.JPG, FileType.JPEG]:
            if IMAGE_PAGE_SERVICE is None:
                IMAGE_PAGE_SERVICE = ImagePageService()
            return IMAGE_PAGE_SERVICE
        else:
            raise ValueError(f"Unsupported file type: {file_type}")