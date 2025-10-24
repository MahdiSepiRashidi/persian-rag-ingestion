from pydantic import BaseModel
from content_type import ContentType
class Content(BaseModel):
    id: str
    content_type: ContentType