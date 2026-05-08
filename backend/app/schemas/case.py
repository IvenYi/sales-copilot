from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


class CaseBase(BaseModel):
    title: str = Field(..., max_length=255)
    description: Optional[str] = None
    industry: Optional[str] = Field(None, max_length=50)
    category: Optional[str] = Field(None, max_length=50)
    product: Optional[str] = Field(None, max_length=50)
    file_path: Optional[str] = None
    tags: Optional[List[str]] = []
    is_featured: Optional[bool] = False


class CaseCreate(CaseBase):
    pass


class CaseUpdate(CaseBase):
    title: Optional[str] = Field(None, max_length=255)


class CaseResponse(CaseBase):
    id: int
    views: int
    created_at: datetime

    class Config:
        from_attributes = True


class CaseListResponse(BaseModel):
    total: int
    items: List[CaseResponse]
