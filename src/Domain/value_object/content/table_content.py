from content.content import Content
from typing import List
from pydantic import Field

class TableContent(Content):
    columns: List[str]
    rows: List[List[str]]
    transposed: bool = Field(description="Whether the table is transposed")
