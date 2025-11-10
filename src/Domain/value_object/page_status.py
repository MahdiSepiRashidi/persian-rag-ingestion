from enum import Enum

class PageStatus(Enum):
    BYTES_LOADED = "bytes_loaded"
    SUMMARY_CREATED = "summary_created"
    OBJECT_PERSISTED = "object_persisted"
    VECTOR_PERSISTED = "vector_persisted"
    