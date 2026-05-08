from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime
from decimal import Decimal


class CustomerBase(BaseModel):
    name: str = Field(..., max_length=255)
    contact_person: Optional[str] = Field(None, max_length=100)
    phone: Optional[str] = Field(None, max_length=20)
    email: Optional[str] = Field(None, max_length=100)
    company_address: Optional[str] = None
    industry: Optional[str] = Field(None, max_length=50)
    status: Optional[str] = Field("潜在客户", max_length=20)
    estimated_value: Optional[Decimal] = None
    source: Optional[str] = Field(None, max_length=50)
    tags: Optional[List[str]] = []
    notes: Optional[str] = None


class CustomerCreate(CustomerBase):
    pass


class CustomerUpdate(CustomerBase):
    name: Optional[str] = Field(None, max_length=255)


class CustomerResponse(CustomerBase):
    id: int
    created_at: datetime
    updated_at: datetime
    last_contact_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class CustomerListResponse(BaseModel):
    total: int
    items: List[CustomerResponse]
