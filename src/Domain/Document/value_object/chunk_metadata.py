from pydantic import BaseModel


class ChunkMetadata(BaseModel):
    """
    Value Object: Immutable metadata attached to a TextChunk.
    Describes position and context within the source document.
    """
    page_number: int | None = None
    block_number: int | None = None
    section_title: str | None = None
    chunk_size: int | None = None
    department: str | None = None
    document_id: str | None = None