from pydantic import BaseModel
from typing import List
from ..value_object.content.content import Content
from ..value_object.page_status import PageStatus

class Page(BaseModel):
    id: int
    page_number: int
    extracted_text: str
    screenshot: bytes
    status: PageStatus
    content_list: List[Content] = []
    content_json: dict = {}

    def processed(self):
        self.status = PageStatus.PROCESSED
    
    def generate_content_json(self):
        pass


