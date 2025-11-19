from typing import List
from src.domain.entity.page import Page
import threading
import time
from abc import abstractmethod
import logging

class PageService:
    def __init__(self, ingestion_limit_per_minute=15):
        self.limit = ingestion_limit_per_minute
        self.tokens = ingestion_limit_per_minute
        self.lock = threading.Lock()
        t = threading.Thread(target=self._refill_tokens, daemon=True)
        t.start()

    @abstractmethod
    def extract(self, file_bytes: bytes, document_id: str) -> List[Page]:
        pass
    
    @abstractmethod
    def _summarize(self, page: Page) -> Page:
        pass

    def summarize(self, page):
        self.acquire()
        return self._summarize(page)
    
    @abstractmethod
    def _ocr(self, page: Page) -> Page:
        pass

    def ocr(self, page):
        self.acquire()
        return self._ocr(page)

    def _refill_tokens(self):
        while True:
            logging.info("API limit reached. waiting for 60 seconds and continue after that")
            time.sleep(60)
            with self.lock:
                self.tokens = self.limit

    def acquire(self):
        while True:
            with self.lock:
                if self.tokens > 0:
                    self.tokens -= 1
                    return
            time.sleep(0.1)  # small wait before retry