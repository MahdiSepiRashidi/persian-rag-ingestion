from content import Content
from content_type import ContentType

class HeaderContent(Content):
    type: ContentType = ContentType.HEADER
    text: str