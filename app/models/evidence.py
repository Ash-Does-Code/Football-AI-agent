from datetime import datetime
from typing import Optional

from pydantic import BaseModel, HttpUrl

from models.enums import ProviderType


class Evidence(BaseModel):
    provider: ProviderType 

    source: str

    source_type: str

    title: Optional[str] = None

    content: str

    url: Optional[HttpUrl] = None

    published_at: Optional[datetime] = None

    confidence: float = 1.0