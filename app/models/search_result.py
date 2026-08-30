from typing import List

from pydantic import BaseModel

from models.evidence import Evidence


class SearchResult(BaseModel):
    query: str

    evidence: List[Evidence]