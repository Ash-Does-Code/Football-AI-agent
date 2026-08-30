from enum import Enum


class ProviderType(str, Enum):
    WEB = "web"
    TWITTER = "twitter"
    FOOTBALL_API = "football_api"