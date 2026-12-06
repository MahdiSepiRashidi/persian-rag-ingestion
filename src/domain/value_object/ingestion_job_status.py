from enum import Enum


class IngestionJobStatus(Enum):
    LISTED = "listed"
    IN_PROGRESS = "in_progress"
    FAILED = "failed"
    DONE = "done"
