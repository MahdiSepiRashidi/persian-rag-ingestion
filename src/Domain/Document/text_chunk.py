from pydantic import BaseModel


class TextChunk(BaseModel):
    id: ChunkId
    text: str
    metadata: ChunkMetadata