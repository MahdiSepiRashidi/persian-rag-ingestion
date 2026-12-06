from src.domain.factory.page_service_factory import PageServiceFactory
from src.domain.service.page_service import PageService
from src.domain.value_object.object_type import ObjectType
from src.infrastructure.service.page_service.docx_page_service import DocxPageService
from src.infrastructure.service.page_service.excel_page_service import ExcelPageService
from src.infrastructure.service.page_service.image_page_service import ImagePageService
from src.infrastructure.service.page_service.pdf_page_service import PdfPageService

PDF_PAGE_SERVICE = None
DOCX_PAGE_SERVICE = None
IMAGE_PAGE_SERVICE = None
EXCEL_PAGE_SERVICE = None


class PageServiceFactoryImpl(PageServiceFactory):
    def create(self, file_type: ObjectType) -> PageService:
        global PDF_PAGE_SERVICE
        global DOCX_PAGE_SERVICE
        global IMAGE_PAGE_SERVICE
        global EXCEL_PAGE_SERVICE
        if file_type == ObjectType.PDF:
            if PDF_PAGE_SERVICE is None:
                PDF_PAGE_SERVICE = PdfPageService()
            return PDF_PAGE_SERVICE
        elif file_type == ObjectType.DOCX:
            if DOCX_PAGE_SERVICE is None:
                DOCX_PAGE_SERVICE = DocxPageService()
            return DOCX_PAGE_SERVICE
        elif file_type in [ObjectType.PNG, ObjectType.JPG, ObjectType.JPEG]:
            if IMAGE_PAGE_SERVICE is None:
                IMAGE_PAGE_SERVICE = ImagePageService()
            return IMAGE_PAGE_SERVICE
        elif file_type == ObjectType.EXCEL:
            if EXCEL_PAGE_SERVICE is None:
                EXCEL_PAGE_SERVICE = ExcelPageService()
            return EXCEL_PAGE_SERVICE
        else:
            raise ValueError(f"Unsupported file type: {file_type}")
