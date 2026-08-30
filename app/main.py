from app.models.enums import ProviderType
from app.models.search_request import SearchRequest

from app.providers.brave import BraveSearchProvider
from app.services.web_search import WebSearchService


def main():

    service = WebSearchService([
        BraveSearchProvider(),
    ])

    request = SearchRequest(
        query="Rodrygo Arsenal transfer",
        providers=[
            ProviderType.WEB
        ],
        max_results=5
    )

    result = service.search(request)

    for evidence in result.evidence:
        print("=" * 80)
        print(evidence.title)
        print(evidence.source)
        print(evidence.url)
        print(evidence.content)


if __name__ == "__main__":
    main()