from pydantic import BaseModel
from .content_type import ContentType
class Content(BaseModel):
    content_type: ContentType
    value: str = ""