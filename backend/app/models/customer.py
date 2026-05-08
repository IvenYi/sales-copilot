from sqlalchemy import Column, Integer, String, Text, DECIMAL, DateTime, JSON
from sqlalchemy.sql import func
from ..database import Base


class Customer(Base):
    __tablename__ = "customers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    contact_person = Column(String(100))
    phone = Column(String(20))
    email = Column(String(100))
    company_address = Column(Text)
    industry = Column(String(50), index=True)
    status = Column(String(20), default="潜在客户", index=True)
    estimated_value = Column(DECIMAL(10, 2))
    source = Column(String(50))
    tags = Column(JSON)  # SQLite 支持 JSON
    notes = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    last_contact_at = Column(DateTime(timezone=True))
