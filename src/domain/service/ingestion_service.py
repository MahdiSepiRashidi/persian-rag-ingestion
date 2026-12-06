import concurrent.futures
from typing import List

from src.domain.entity.page import Page
from src.domain.exception import PageSummarizationFailed
from src.domain.factory.page_service_factory import PageServiceFactory
from src.domain.value_object.object_type import ObjectType
from src.domain.value_object.page_status import PageStatus


class IngestionService:
    def __init__(self, page_service_factory: PageServiceFactory):
        self.page_service_factory = page_service_factory

    def ingest(self, data: bytes, file_type: ObjectType, document_id: str) -> List[Page]:
        page_service = self.page_service_factory.create(ObjectType(file_type))

        # 1. Extraction remains sequential
        pages = page_service.extract(data, document_id)

        if not pages:
            return []

        # 2. Parallel Summarization
        processed_pages = []

        with concurrent.futures.ThreadPoolExecutor() as executor:
            futures = [executor.submit(page_service.ocr, page) for page in pages]

            # Process results as they are completed
            for future in concurrent.futures.as_completed(futures):
                try:
                    # Get the result from the completed future.
                    # If the task raised an exception, .result() will re-raise it here.
                    ocred_page = future.result()

                    if ocred_page.text:
                        ocred_page.status = PageStatus.TEXT_CREATED
                        processed_pages.append(ocred_page)
                    else:
                        raise PageSummarizationFailed(ocred_page.object_id)

                except Exception as e:
                    executor.shutdown(wait=False, cancel_futures=True)
                    raise e

        processed_pages = self.add_overlap(processed_pages)

        # 3. Return the new list of processed pages
        return processed_pages

    def add_overlap(self, pages: List[Page]) -> List[Page]:
        if len(pages) < 2:
            return pages
        texts = [page.text for page in pages]
        for i, page in enumerate(pages):
            page.text = (
                (texts[i - 1][-100:] if i > 0 else "")
                + texts[i]
                + (texts[i + 1][:100] if i + 1 < len(pages) else "")
            )
        return pages
