import httpx
from typing import List, Optional
from ..config import settings


class DeepSeekService:
    """DeepSeek V4 AI 服务"""

    def __init__(self):
        self.api_key = settings.DEEPSEEK_API_KEY
        self.api_base = settings.DEEPSEEK_API_BASE
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

    async def generate_embedding(self, text: str) -> List[float]:
        """
        生成文本向量嵌入

        Args:
            text: 要生成嵌入的文本

        Returns:
            向量嵌入列表
        """
        if not self.api_key:
            raise ValueError("DeepSeek API Key 未配置")

        async with httpx.AsyncClient() as client:
            response = await client.post(
                f"{self.api_base}/embeddings",
                headers=self.headers,
                json={
                    "model": "deepseek-chat",
                    "input": text
                },
                timeout=30.0
            )
            response.raise_for_status()
            data = response.json()
            return data["data"][0]["embedding"]

    async def chat_completion(
        self,
        messages: List[dict],
        temperature: float = 0.7,
        max_tokens: int = 2000
    ) -> str:
        """
        调用 DeepSeek 聊天补全 API

        Args:
            messages: 对话消息列表
            temperature: 温度参数
            max_tokens: 最大 token 数

        Returns:
            AI 回复内容
        """
        if not self.api_key:
            raise ValueError("DeepSeek API Key 未配置")

        async with httpx.AsyncClient() as client:
            response = await client.post(
                f"{self.api_base}/chat/completions",
                headers=self.headers,
                json={
                    "model": "deepseek-chat",
                    "messages": messages,
                    "temperature": temperature,
                    "max_tokens": max_tokens
                },
                timeout=60.0
            )
            response.raise_for_status()
            data = response.json()
            return data["choices"][0]["message"]["content"]

    async def semantic_search(
        self,
        query: str,
        documents: List[dict],
        top_k: int = 10
    ) -> List[dict]:
        """
        语义搜索（使用 AI 直接比较相似度）

        Args:
            query: 搜索查询
            documents: 文档列表，每个文档包含 id, content 等字段
            top_k: 返回前 k 个结果

        Returns:
            相关文档列表，按相关度排序
        """
        if not documents:
            return []

        # 构建提示词
        docs_text = "\n\n".join([
            f"文档 {i+1} (ID: {doc.get('id', 'N/A')}):\n{doc.get('content', '')}"
            for i, doc in enumerate(documents[:50])  # 限制文档数量避免超长
        ])

        prompt = f"""你是一个智能搜索助手。用户查询："{query}"

请从以下文档中找出与查询最相关的文档，按相关度从高到低排序。

{docs_text}

请返回最相关的 {min(top_k, len(documents))} 个文档的 ID，用逗号分隔。只返回 ID，不要其他内容。"""

        messages = [
            {"role": "system", "content": "你是一个专业的语义搜索助手，擅长理解用户意图并找到最相关的内容。"},
            {"role": "user", "content": prompt}
        ]

        # 调用 AI
        response = await self.chat_completion(messages, temperature=0.3)

        # 解析返回的 ID
        try:
            result_ids = [int(id.strip()) for id in response.split(",") if id.strip().isdigit()]
        except:
            result_ids = []

        # 根据 ID 返回文档
        results = []
        for doc_id in result_ids:
            for doc in documents:
                if doc.get("id") == doc_id:
                    results.append(doc)
                    break

        return results[:top_k]


# 创建全局实例
deepseek_service = DeepSeekService()
