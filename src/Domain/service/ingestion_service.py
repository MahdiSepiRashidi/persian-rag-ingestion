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
        
        # Use ThreadPoolExecutor for I/O-bound tasks (like API calls)
        # For CPU-bound tasks, switch this to:
        # concurrent.futures.ProcessPoolExecutor()
        with concurrent.futures.ThreadPoolExecutor() as executor:
            
            # Submit all summarization tasks to the pool
            # We create a list of 'Future' objects
            futures = [executor.submit(page_service.summarize, page) for page in pages]
            
            # Process results as they are completed
            for future in concurrent.futures.as_completed(futures):
                try:
                    # Get the result from the completed future.
                    # If the task raised an exception, .result() will re-raise it here.
                    summarized_page = future.result()
                    
                    if summarized_page.summary:
                        summarized_page.status = PageStatus.SUMMARY_CREATED
                        processed_pages.append(summarized_page)
                    else:
                        # If summarization "succeeded" but returned no summary,
                        # raise the specific exception as per original logic.
                        raise PageSummarizationFailed(summarized_page.object_id)
                
                except Exception as e:
                    # This block catches exceptions from:
                    # 1. The summarize() task itself (e.g., API error)
                    # 2. The PageSummarizationFailed we just raised above
                    
                    # We will cancel all other pending tasks and re-raise.
                    # This preserves your original "fail-fast" behavior.
                    executor.shutdown(wait=False, cancel_futures=True)
                    raise e # Re-raise the exception to stop ingestion

        # 3. Return the new list of processed pages
        return processed_pages