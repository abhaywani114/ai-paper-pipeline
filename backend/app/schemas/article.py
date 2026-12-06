from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field


class ArticleSummary(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    description: str
    keywords: list[str]
    created_at: datetime


class ArticleDetail(ArticleSummary):
    markdown: str
    original_filename: str
