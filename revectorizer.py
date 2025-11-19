"""this module is for revectorizing the objects in minio for test purposes"""
from dependencies import get_object_repository
from src.domain.entity.page import Page
from src.domain.port import vector_repository
from src.domain.service import page_service
from src.domain.value_object.object_type import ObjectType
import concurrent.futures
from src.infrastructure.factory.page_service_factory import PageServiceFactoryImpl
from src.domain.value_object.page_status import PageStatus
from src.domain.exception import PageSummarizationFailed
from dependencies import get_vector_page_repository
from typing import List
import pickle

def add_overlap(pages: List[Page]) -> List[Page]:
    for i, page in enumerate(pages):
        if i == 0:
            page.text = page.text + pages[i+1].text[:100]
        elif i == len(pages) - 1:
            page.text = pages[i-1].text[-100:] + page.text
        else:
            page.text = pages[i-1].text[-100:] + page.text + pages[i+1].text[:100]
    return pages

object_repository = get_object_repository()
page_service = PageServiceFactoryImpl().create(ObjectType.PDF)
vector_repository = get_vector_page_repository()
pages= []
for object in object_repository.get_all("evaluation"):
    data = object_repository.get_object_by_id("evaluation", object.object_name)
    pages.append(
        Page(
        object_id=object.object_name,
        document_id="evaluation",
        object_type=ObjectType.PDF,
        data=data,
        pagenum=1
    ))
processed_pages = []
with concurrent.futures.ThreadPoolExecutor() as executor:
    
    # Submit all summarization tasks to the pool
    # We create a list of 'Future' objects
    futures = [executor.submit(page_service.ocr, page) for page in pages]
    
    # Process results as they are completed
    for future in concurrent.futures.as_completed(futures):
        try:
            # Get the result from the completed future.
            # If the task raised an exception, .result() will re-raise it here.
            ocred_page = future.result()
            
            if ocred_page.text:
                ocred_page.status = PageStatus.SUMMARY_CREATED
                processed_pages.append(ocred_page)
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
processed_pages = add_overlap(processed_pages)
with open("data.pkl", "wb") as f:
    pickle.dump(processed_pages, f)
vector_repository.create_all(processed_pages, "evaluation")







