from src.domain.service.page_extractor import PageExtractor
from src.domain.value_object.page import Page
from typing import List
from src.infrastructure.utils.file_loader import load_bytes
from PIL import Image
import io
class ImagePageExtractor(PageExtractor):
    def extract(self, file_url: str) -> List[Page]:
        # Step 1: Load image bytes
        image_bytes = load_bytes(file_url)

        # Step 2: Open image from bytes
        with Image.open(io.BytesIO(image_bytes)) as img:
            # Step 3: Convert to PNG format in memory
            png_buffer = io.BytesIO()
            img.convert("RGB").save(png_buffer, format="PNG")
            png_bytes = png_buffer.getvalue()

        # Step 4: Return as a list with one Page object
        return [Page(pagenum=1, image=png_bytes)]