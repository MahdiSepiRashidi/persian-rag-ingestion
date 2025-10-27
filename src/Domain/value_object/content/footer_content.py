from content import Content
from content_type import ContentType

class FooterContent(Content):
    type: ContentType = ContentType.FOOTER
    text: str