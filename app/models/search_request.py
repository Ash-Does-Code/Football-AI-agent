from typing import List

from pydantic import BaseModel

from models.enums import ProviderType


class SearchRequest(BaseModel):
    query: str

    providers: List[ProviderType]

    max_results: int = 5