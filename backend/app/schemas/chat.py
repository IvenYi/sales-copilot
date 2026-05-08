from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class ChatMessageBase(BaseModel):
    customer_id: int
    sender: str = Field(..., max_length=50)
    content: str
    message_type: Optional[str] = Field("text", max_length=20)
    file_path: Optional[str] = None
    timestamp: datetime
    wechat_msg_id: Optional[str] = Field(None, max_length=100)


class ChatMessageCreate(ChatMessageBase):
    pass


class ChatMessageResponse(ChatMessageBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True
