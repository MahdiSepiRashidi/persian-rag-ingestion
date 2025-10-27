from typing import List

from pydantic import BaseModel
from ..value_object.file_type import FileType
from ..value_object.document_status import DocumentStatus
from .page import Page
from pydantic import Field
import uuid

class Document(BaseModel):
    id: str =str(uuid.uuid4())
    file_name: str
    organization_id: str
    department: str
    file_type: FileType
    # put a constraint on the file size
    file_content: bytes
    page_count: int = Field(..., gt=0, le=10)
    status: DocumentStatus

    file_size: int = Field(...,deafult=None, gt=0, le=20000000)
    page_list: List[Page] = []

    def preprocessed(self):
        self.status = DocumentStatus.PREPROCESSED
    
    def processed(self):
        self.status = DocumentStatus.PREPROCESSED
    
    def add_pages(pages: List[Page]):
        self.page_list = pages

    