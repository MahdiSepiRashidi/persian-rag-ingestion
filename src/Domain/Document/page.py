from pydantic import BaseModel
from typing import List
from content.content import Content

class Page(BaseModel):
    id: str
    document_id: str
    page_number: int
    extracted_text: str
    screenshot: bytes
    content_list: List[Content]


