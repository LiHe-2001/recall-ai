from datetime import datetime

from pydantic import BaseModel


class ContentAnalysis(BaseModel):
    summary: str
    category: str
    subcategory: str
    tags: list[str]
    concepts: list[str]
    key_points: list[str]


class SavedItem(BaseModel):
    platform: str
    content_type: str
    content_source: str

    title: str
    url: str
    author: str | None = None
    saved_at: datetime | None = None

    raw_content: str

    analysis: ContentAnalysis | None = None