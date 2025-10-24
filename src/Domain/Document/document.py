from typing import List

from pydantic import BaseModel
from value_object.file_type import FileType
from page import Page

class Document(BaseModel):
    id: str
    organization_id: str
    file_type: FileType
    file_size: int
    page_count: int
    page_list: List[Page]
