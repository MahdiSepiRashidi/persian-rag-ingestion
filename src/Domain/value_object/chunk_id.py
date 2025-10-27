from pydantic import BaseModel
class ChunkId(BaseModel):
    document_id: str
    index: int

    @property
    def value(self) -> str:
        return f"{self.document_id}#chunk_{self.index}"