from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session
from typing import List
import re
import os
from datetime import datetime
from ..database import get_db
from ..models.chat import ChatMessage
from ..models.customer import Customer
from ..config import settings

router = APIRouter(prefix="/chats", tags=["chats"])


@router.post("/import")
async def import_wechat_chat(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    """
    导入微信聊天记录文本文件

    文件格式示例：
    2024-05-08 09:15:23 张经理
    你好，我们公司需要做一批汽车零部件的失效分析

    2024-05-08 09:16:45 我
    您好！请问是什么类型的零部件呢？
    """

    if not file.filename.endswith('.txt'):
        raise HTTPException(status_code=400, detail="只支持 .txt 文件")

    try:
        # 读取文件内容
        content = await file.read()
        text = content.decode('utf-8', errors='ignore')

        # 解析聊天记录
        messages = parse_wechat_chat(text)

        if not messages:
            raise HTTPException(status_code=400, detail="未能解析出有效的聊天记录")

        # 识别客户名称（从第一条非"我"的消息中获取）
        customer_name = None
        for msg in messages:
            if msg['sender'] != '我':
                customer_name = msg['sender']
                break

        if not customer_name:
            raise HTTPException(status_code=400, detail="未能识别客户名称")

        # 查找或创建客户
        customer = db.query(Customer).filter(
            Customer.contact_person == customer_name
        ).first()

        if not customer:
            # 自动创建客户
            customer = Customer(
                name=f"{customer_name}的公司",
                contact_person=customer_name,
                status="潜在客户",
                notes=f"通过微信聊天记录自动创建于 {datetime.now().strftime('%Y-%m-%d')}"
            )
            db.add(customer)
            db.commit()
            db.refresh(customer)

        # 保存聊天记录
        imported_count = 0
        skipped_count = 0

        for msg in messages:
            # 检查是否已存在（根据时间戳和内容）
            existing = db.query(ChatMessage).filter(
                ChatMessage.customer_id == customer.id,
                ChatMessage.timestamp == msg['timestamp'],
                ChatMessage.content == msg['content']
            ).first()

            if existing:
                skipped_count += 1
                continue

            chat_message = ChatMessage(
                customer_id=customer.id,
                sender=msg['sender'],
                content=msg['content'],
                timestamp=msg['timestamp'],
                is_from_me=(msg['sender'] == '我'),
                message_type='text'
            )
            db.add(chat_message)
            imported_count += 1

        db.commit()

        return {
            "success": True,
            "customer_id": customer.id,
            "customer_name": customer_name,
            "imported_count": imported_count,
            "skipped_count": skipped_count,
            "total_messages": len(messages)
        }

    except UnicodeDecodeError:
        raise HTTPException(status_code=400, detail="文件编码错误，请确保文件是 UTF-8 编码")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"导入失败: {str(e)}")


def parse_wechat_chat(text: str) -> List[dict]:
    """
    解析微信聊天记录文本

    格式：
    2024-05-08 09:15:23 张经理
    消息内容

    2024-05-08 09:16:45 我
    消息内容
    """
    messages = []
    lines = text.split('\n')

    i = 0
    while i < len(lines):
        line = lines[i].strip()

        # 匹配消息头：时间 + 发送者
        match = re.match(r'(\d{4}-\d{2}-\d{2}\s+\d{2}:\d{2}:\d{2})\s+(.+)', line)

        if match:
            timestamp_str = match.group(1)
            sender = match.group(2).strip()

            # 读取消息内容
            content_lines = []
            i += 1

            while i < len(lines):
                next_line = lines[i].strip()

                if not next_line:
                    i += 1
                    break

                if re.match(r'\d{4}-\d{2}-\d{2}\s+\d{2}:\d{2}:\d{2}', next_line):
                    break

                content_lines.append(next_line)
                i += 1

            content = '\n'.join(content_lines)

            if content:
                try:
                    timestamp = datetime.strptime(timestamp_str, '%Y-%m-%d %H:%M:%S')
                    messages.append({
                        'timestamp': timestamp,
                        'sender': sender,
                        'content': content
                    })
                except ValueError:
                    pass
        else:
            i += 1

    return messages


@router.get("/customer/{customer_id}")
def get_customer_chats(
    customer_id: int,
    db: Session = Depends(get_db)
):
    """获取指定客户的所有聊天记录"""
    chats = db.query(ChatMessage).filter(
        ChatMessage.customer_id == customer_id
    ).order_by(ChatMessage.timestamp.asc()).all()

    return chats


@router.delete("/{chat_id}")
def delete_chat(
    chat_id: int,
    db: Session = Depends(get_db)
):
    """删除聊天记录"""
    chat = db.query(ChatMessage).filter(ChatMessage.id == chat_id).first()
    if not chat:
        raise HTTPException(status_code=404, detail="聊天记录不存在")

    db.delete(chat)
    db.commit()
    return {"success": True}


@router.post("/sync")
def sync_wechat_directory(db: Session = Depends(get_db)):
    """
    从配置的目录批量同步微信聊天记录
    """
    # 获取配置的同步目录
    sync_dir = settings.WECHAT_SYNC_DIRECTORY

    if not sync_dir:
        raise HTTPException(status_code=400, detail="未配置微信聊天记录同步目录")

    if not os.path.exists(sync_dir):
        raise HTTPException(status_code=400, detail=f"同步目录不存在: {sync_dir}")

    if not os.path.isdir(sync_dir):
        raise HTTPException(status_code=400, detail=f"路径不是目录: {sync_dir}")

    # 扫描目录下所有 .txt 文件
    txt_files = []
    for root, dirs, files in os.walk(sync_dir):
        for file in files:
            if file.endswith('.txt'):
                txt_files.append(os.path.join(root, file))

    if not txt_files:
        return {
            "success": True,
            "total_files": 0,
            "processed_files": 0,
            "total_imported": 0,
            "total_skipped": 0,
            "message": "未找到任何 .txt 文件"
        }

    # 处理每个文件
    total_imported = 0
    total_skipped = 0
    processed_files = 0
    failed_files = []

    for file_path in txt_files:
        try:
            # 读取文件
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                text = f.read()

            # 解析聊天记录
            messages = parse_wechat_chat(text)

            if not messages:
                continue

            # 识别客户名称
            customer_name = None
            for msg in messages:
                if msg['sender'] != '我':
                    customer_name = msg['sender']
                    break

            if not customer_name:
                continue

            # 查找或创建客户
            customer = db.query(Customer).filter(
                Customer.contact_person == customer_name
            ).first()

            if not customer:
                customer = Customer(
                    name=f"{customer_name}的公司",
                    contact_person=customer_name,
                    status="潜在客户",
                    notes=f"通过微信聊天记录自动创建于 {datetime.now().strftime('%Y-%m-%d')}"
                )
                db.add(customer)
                db.commit()
                db.refresh(customer)

            # 保存聊天记录（增量更新）
            for msg in messages:
                # 检查是否已存在
                existing = db.query(ChatMessage).filter(
                    ChatMessage.customer_id == customer.id,
                    ChatMessage.timestamp == msg['timestamp'],
                    ChatMessage.content == msg['content']
                ).first()

                if existing:
                    total_skipped += 1
                    continue

                chat_message = ChatMessage(
                    customer_id=customer.id,
                    sender=msg['sender'],
                    content=msg['content'],
                    timestamp=msg['timestamp'],
                    is_from_me=(msg['sender'] == '我'),
                    message_type='text'
                )
                db.add(chat_message)
                total_imported += 1

            db.commit()
            processed_files += 1

        except Exception as e:
            failed_files.append({
                "file": os.path.basename(file_path),
                "error": str(e)
            })
            continue

    return {
        "success": True,
        "total_files": len(txt_files),
        "processed_files": processed_files,
        "total_imported": total_imported,
        "total_skipped": total_skipped,
        "failed_files": failed_files
    }
