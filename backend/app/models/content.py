from datetime import datetime

from pydantic import BaseModel, Field


class ContentAnalysis(BaseModel):
    summary: str
    category: str
    subcategory: str
    tags: list[str] = Field(min_length=5, max_length=5)
    key_points: list[str] = Field(min_length=3, max_length=3)


class SavedItem(BaseModel):
    platform: str
    content_type: str
    title: str
    url: str
    author: str | None = None
    saved_at: datetime | None = None
    raw_content: str

    analysis: ContentAnalysis | None = None