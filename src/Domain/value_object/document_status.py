from enum import Enum

class DocumentStatus(Enum):
    BYTES_LOADED = "bytes_loaded"
    INGESTED = "ingested"
    PAGES_PERSISTED = "pages_persisted"
    OBJECT_PERSISTED = "object_persisted"
    
