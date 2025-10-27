from pydantic import BaseModel
from value_object.chunk_id import ChunkId
from value_object.chunk_metadata import ChunkMetadata

class TextChunk(BaseModel):
    id: ChunkId
    text: str
    metadata: ChunkMetadata