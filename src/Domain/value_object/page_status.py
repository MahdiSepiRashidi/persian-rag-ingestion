from enum import Enum

class PageStatus(Enum):
    BYTES_LOADED = "bytes_loaded"
    TEXT_CREATED = "text_created"
    OBJECT_PERSISTED = "object_persisted"
    VECTOR_PERSISTED = "vector_persisted"
    