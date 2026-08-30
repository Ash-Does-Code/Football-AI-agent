from abc import ABC, abstractmethod
from typing import List

from models.evidence import Evidence
from models.enums import ProviderType
from models.search_request import SearchRequest


class SearchProvider(ABC):
    @property
    @abstractmethod
    def provider_type(self) -> ProviderType:
        """Returns the provider type."""
        pass

    @abstractmethod
    def search(self, request: SearchRequest) -> List[Evidence]:
        """Executes the search and returns evidence."""
        pass