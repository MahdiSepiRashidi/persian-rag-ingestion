from pydantic import BaseModel
#from .document import Document
from datetime import datetime
import uuid
from typing import Optional

class Content(BaseModel):
    internal_id: str =str(uuid.uuid4())
    document_id: str
    text: str
    pagenum: int
    content_type: str
    #document: Document 
    created_at: datetime
    image_url: Optional[str]
