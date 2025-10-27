from enum import Enum

class DocumentStatus(Enum):
    NOT_PROCESSED = "not_processed"
    PREPROCESSED = "preprocessed"
    PROCESSED = "processed"
