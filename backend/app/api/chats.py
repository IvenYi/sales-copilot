from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import Optional
from datetime import datetime
from ..database import get_db
from ..models.chat import ChatMessage
from ..schemas.chat import ChatMessageCreate, ChatMessageResponse

router = APIRouter(prefix="/customers/{customer_id}/chats", tags=["chats"])


@router.get("", response_model=list[ChatMessageResponse])
def get_customer_chats(
    customer_id: int,
    page: int = Query(1, ge=1),
    page_size: int = Query(50, ge=1, le=200),
    start_date: Optional[datetime] = None,
    end_date: Optional[datetime] = None,
    db: Session = Depends(get_db)
):
    """获取客户聊天记录"""
    query = db.query(ChatMessage).filter(ChatMessage.customer_id == customer_id)

    # 日期过滤
    if start_date:
        query = query.filter(ChatMessage.timestamp >= start_date)
    if end_date:
        query = query.filter(ChatMessage.timestamp <= end_date)

    # 分页
    offset = (page - 1) * page_size
    items = query.order_by(ChatMessage.timestamp.desc()).offset(offset).limit(page_size).all()

    return items


@router.post("", response_model=ChatMessageResponse, status_code=201)
def create_chat_message(
    customer_id: int,
    message: ChatMessageCreate,
    db: Session = Depends(get_db)
):
    """创建聊天记录"""
    if message.customer_id != customer_id:
        raise HTTPException(status_code=400, detail="customer_id 不匹配")

    db_message = ChatMessage(**message.model_dump())
    db.add(db_message)
    db.commit()
    db.refresh(db_message)
    return db_message
