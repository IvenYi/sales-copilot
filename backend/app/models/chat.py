from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean, ForeignKey
from sqlalchemy.sql import func
from ..database import Base


class ChatMessage(Base):
    __tablename__ = "chat_messages"

    id = Column(Integer, primary_key=True, index=True)
    customer_id = Column(Integer, ForeignKey("customers.id"), index=True)
    sender = Column(String(50), nullable=False)
    content = Column(Text, nullable=False)
    message_type = Column(String(20), default="text")
    file_path = Column(Text)
    timestamp = Column(DateTime(timezone=True), nullable=False, index=True)
    wechat_msg_id = Column(String(100), unique=True)
    is_from_me = Column(Boolean, default=False)  # 是否是我发送的
    created_at = Column(DateTime(timezone=True), server_default=func.now())
