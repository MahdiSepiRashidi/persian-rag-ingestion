from src.domain.service.page_service import PageService
from src.domain.entity.page import Page
from src.domain.value_object.object_type import ObjectType
from typing import List
from PIL import Image
import io

class ImagePageService(PageService):
    def extract(self, file_bytes, document_id) -> List[Page]:
        # Step 1: Load image bytes
        image_bytes = file_bytes

        # Step 2: Open image from bytes
        with Image.open(io.BytesIO(image_bytes)) as img:
            # Step 3: Convert to PNG format in memory
            png_buffer = io.BytesIO()
            img.convert("RGB").save(png_buffer, format="PNG")
            png_bytes = png_buffer.getvalue()

        # Step 4: Return as a list with one Page object
        return [Page(pagenum=1, page_bytes=png_bytes, document_id=document_id, file_type=ObjectType.PNG)]
    def summarize(self, page: Page) -> Page:
        pass