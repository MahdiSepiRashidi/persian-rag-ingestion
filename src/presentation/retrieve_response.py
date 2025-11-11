from pydantic import BaseModel, AnyUrl


class RetrievePagesResponse(BaseModel):
    summary: str
    pages: list[AnyUrl]
    
    
