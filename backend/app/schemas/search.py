from pydantic import BaseModel, Field
from typing import List, Optional


class SearchQuery(BaseModel):
    query: str = Field(..., description="搜索查询文本")
    type: Optional[str] = Field("chat", description="搜索类型：chat, customer, case")
    limit: Optional[int] = Field(10, ge=1, le=50, description="返回结果数量")


class SearchResult(BaseModel):
    id: int
    type: str
    content: str
    relevance: float
    metadata: Optional[dict] = None


class SearchResponse(BaseModel):
    query: str
    results: List[SearchResult]
    total: int
