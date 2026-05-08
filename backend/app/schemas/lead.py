from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


class LeadBase(BaseModel):
    source: str = Field(..., max_length=50)
    title: str = Field(..., max_length=255)
    description: Optional[str] = None
    url: Optional[str] = None
    user_name: Optional[str] = Field(None, max_length=100)
    location: Optional[str] = Field(None, max_length=100)
    priority: Optional[str] = Field("medium", max_length=20)
    status: Optional[str] = Field("new", max_length=20)
    tags: Optional[List[str]] = []
    raw_data: Optional[dict] = None


class LeadCreate(LeadBase):
    pass


class LeadUpdate(BaseModel):
    priority: Optional[str] = Field(None, max_length=20)
    status: Optional[str] = Field(None, max_length=20)
    tags: Optional[List[str]] = None


class LeadResponse(LeadBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True


class LeadListResponse(BaseModel):
    total: int
    items: List[LeadResponse]
