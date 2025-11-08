from pydantic import BaseModel
from io import BytesIO

class Page(BaseModel):
    pagenum: int
    image: bytes

    def get_bytesio(self) -> BytesIO:
        return BytesIO(self.image)
