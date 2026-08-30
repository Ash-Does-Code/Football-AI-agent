from typing import Dict, List

from app.models.enums import ProviderType
from app.models.evidence import Evidence
from app.models.search_request import SearchRequest
from app.models.search_result import SearchResult
from app.providers.base import SearchProvider


class WebSearchService:

    def __init__(self, providers: List[SearchProvider]):
        self.providers: Dict[ProviderType, SearchProvider] = {
            provider.provider_type: provider
            for provider in providers
        }

    def search(self, request: SearchRequest) -> SearchResult:
        evidence: List[Evidence] = []

        for provider_type in request.providers:

            provider = self.providers.get(provider_type)

            if provider is None:
                raise ValueError(
                    f"No provider registered for {provider_type}"
                )

            results = provider.search(request)

            evidence.extend(results)

        return SearchResult(
            query=request.query,
            evidence=evidence
        )