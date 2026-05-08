from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from ..database import get_db
from ..models.chat import ChatMessage
from ..models.customer import Customer
from ..models.case import Case
from ..schemas.search import SearchQuery, SearchResponse, SearchResult
from ..services.ai_service import deepseek_service

router = APIRouter(prefix="/search", tags=["search"])


@router.post("/semantic", response_model=SearchResponse)
async def semantic_search(
    search_query: SearchQuery,
    db: Session = Depends(get_db)
):
    """
    语义搜索接口

    支持搜索类型：
    - chat: 聊天记录
    - customer: 客户信息
    - case: 案例库
    """
    query = search_query.query
    search_type = search_query.type
    limit = search_query.limit

    # 根据类型获取数据
    documents = []

    if search_type == "chat":
        # 搜索聊天记录
        chats = db.query(ChatMessage).limit(200).all()
        documents = [
            {
                "id": chat.id,
                "content": f"{chat.sender}: {chat.content}",
                "type": "chat",
                "timestamp": chat.timestamp.isoformat() if chat.timestamp else None,
                "customer_id": chat.customer_id
            }
            for chat in chats
        ]

    elif search_type == "customer":
        # 搜索客户信息
        customers = db.query(Customer).limit(200).all()
        documents = [
            {
                "id": customer.id,
                "content": f"{customer.name} - {customer.contact_person or ''} - {customer.industry or ''} - {customer.notes or ''}",
                "type": "customer",
                "name": customer.name,
                "industry": customer.industry
            }
            for customer in customers
        ]

    elif search_type == "case":
        # 搜索案例
        cases = db.query(Case).limit(200).all()
        documents = [
            {
                "id": case.id,
                "content": f"{case.title} - {case.description or ''} - {case.industry or ''}",
                "type": "case",
                "title": case.title,
                "industry": case.industry
            }
            for case in cases
        ]

    else:
        raise HTTPException(status_code=400, detail="不支持的搜索类型")

    if not documents:
        return SearchResponse(query=query, results=[], total=0)

    # 调用 AI 语义搜索
    try:
        results = await deepseek_service.semantic_search(
            query=query,
            documents=documents,
            top_k=limit
        )

        # 转换为响应格式
        search_results = [
            SearchResult(
                id=doc["id"],
                type=doc["type"],
                content=doc["content"],
                relevance=1.0 - (i * 0.1),  # 简单的相关度评分
                metadata={k: v for k, v in doc.items() if k not in ["id", "type", "content"]}
            )
            for i, doc in enumerate(results)
        ]

        return SearchResponse(
            query=query,
            results=search_results,
            total=len(search_results)
        )

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"搜索失败: {str(e)}")


@router.post("/ask")
async def ask_ai(
    question: str,
    db: Session = Depends(get_db)
):
    """
    AI 问答接口

    用户可以用自然语言提问，AI 会基于数据库内容回答
    """
    try:
        # 获取相关上下文（最近的聊天记录和客户信息）
        recent_chats = db.query(ChatMessage).order_by(ChatMessage.timestamp.desc()).limit(20).all()
        customers = db.query(Customer).limit(10).all()

        context = "最近的聊天记录：\n"
        for chat in recent_chats:
            context += f"- {chat.sender}: {chat.content}\n"

        context += "\n客户信息：\n"
        for customer in customers:
            context += f"- {customer.name} ({customer.industry or '未知行业'})\n"

        # 构建对话
        messages = [
            {
                "role": "system",
                "content": "你是一个销售助手，帮助销售人员管理客户和分析数据。请基于提供的上下文回答问题。"
            },
            {
                "role": "user",
                "content": f"上下文信息：\n{context}\n\n用户问题：{question}"
            }
        ]

        # 调用 AI
        response = await deepseek_service.chat_completion(messages)

        return {
            "question": question,
            "answer": response
        }

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"AI 问答失败: {str(e)}")
