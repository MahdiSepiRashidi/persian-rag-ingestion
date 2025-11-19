import concurrent.futures
from src.domain.factory.page_service_factory import PageServiceFactory
from src.domain.entity.page import Page
from typing import List
from src.domain.value_object.object_type import ObjectType
from src.domain.value_object.page_status import PageStatus
from src.domain.exception import PageSummarizationFailed

class IngestionService:
    def __init__(self, page_service_factory: PageServiceFactory):
        self.page_service_factory = page_service_factory

    def ingest(self, data: bytes, file_type: ObjectType, document_id:str) -> List[Page]:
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
        for i, page in enumerate(pages):
            if i == 0:
                page.text = page.text + pages[i+1].text[:100]
            elif i == len(pages) - 1:
                page.text = pages[i-1].text[-100:] + page.text
            else:
                page.text = pages[i-1].text[-100:] + page.text + pages[i+1].text[:100]
        return pages