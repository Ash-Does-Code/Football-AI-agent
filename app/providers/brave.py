from typing import List

import requests

from config import BRAVE_API_KEY
from models.evidence import Evidence
from models.enums import ProviderType
from models.search_request import SearchRequest
from providers.base import SearchProvider


class BraveSearchProvider(SearchProvider):
    BASE_URL = "https://api.search.brave.com/res/v1/web/search"

    def __init__(self):
        if not BRAVE_API_KEY:
            raise ValueError("BRAVE_API_KEY is not configured")

        self.api_key = BRAVE_API_KEY
    @property
    def provider_type(self) -> ProviderType:
        return ProviderType.WEB

    def search(self, request: SearchRequest) -> List[Evidence]:
        raw_data = self._make_request(request)

        parsed_results = self._parse_response(raw_data)

        evidence = self._to_evidence(parsed_results)

        return evidence

    def _make_request(self, request: SearchRequest) -> dict:
        headers = {
            "Accept": "application/json",
            "X-Subscription-Token": self.api_key,
        }

        params = {
            "q": request.query,
            "count": request.max_results,
        }

        response = requests.get(
            self.BASE_URL,
            headers=headers,
            params=params,
            timeout=15,
        )

        response.raise_for_status()

        return response.json()

    def _parse_response(self, data: dict) -> list[dict]:
        return data.get("web", {}).get("results", [])

    def _to_evidence(self, parsed_results: list[dict]) -> List[Evidence]:
        return [
            self._map_result(result)
            for result in parsed_results
        ]

    def _map_result(self, result: dict) -> Evidence:
        return Evidence(
            provider=ProviderType.WEB,
            source=result.get("profile", {}).get("name", "Unknown"),
            source_type="article",
            title=result.get("title"),
            content=result.get("description", ""),
            url=result.get("url"),
            published_at=None,
            confidence=0.8,
        )