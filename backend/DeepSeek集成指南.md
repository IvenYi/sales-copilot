# DeepSeek API 集成指南

## 概述

本项目集成了 DeepSeek V4 API，提供以下 AI 功能：
- 语义搜索（聊天记录、客户、案例）
- AI 问答助手
- 文本向量嵌入生成

## 配置步骤

### 1. 获取 DeepSeek API Key

访问 [DeepSeek 官网](https://platform.deepseek.com/) 注册并获取 API Key。

### 2. 配置环境变量

编辑 `backend/.env` 文件（如果不存在，复制 `.env.example`）：

```bash
# DeepSeek API 配置
DEEPSEEK_API_KEY=your_api_key_here
DEEPSEEK_API_BASE=https://api.deepseek.com/v1
```

### 3. 重启后端服务

```bash
cd backend
venv\Scripts\python.exe run.py
```

## API 接口

### 1. 语义搜索

**接口**: `POST /api/v1/search/semantic`

**请求体**:
```json
{
  "query": "这个客户之前问过什么产品？",
  "type": "chat",
  "limit": 10
}
```

**参数说明**:
- `query`: 搜索查询文本
- `type`: 搜索类型
  - `chat`: 搜索聊天记录
  - `customer`: 搜索客户信息
  - `case`: 搜索案例库
- `limit`: 返回结果数量（1-50）

**响应示例**:
```json
{
  "query": "这个客户之前问过什么产品？",
  "results": [
    {
      "id": 1,
      "type": "chat",
      "content": "张经理: 你好，我们公司有一批芯片需要做失效分析",
      "relevance": 1.0,
      "metadata": {
        "timestamp": "2024-05-06T14:30:00",
        "customer_id": 1
      }
    }
  ],
  "total": 1
}
```

### 2. AI 问答

**接口**: `POST /api/v1/search/ask`

**请求参数**:
- `question`: 用户问题（query parameter）

**示例**:
```bash
curl -X POST "http://localhost:8000/api/v1/search/ask?question=最近有哪些重要客户？"
```

**响应示例**:
```json
{
  "question": "最近有哪些重要客户？",
  "answer": "根据最近的数据，重要客户包括：\n1. 深圳XX科技有限公司 - 汽车行业\n2. ..."
}
```

## 使用示例

### Python 示例

```python
import httpx

# 语义搜索
async def search_chats(query: str):
    async with httpx.AsyncClient() as client:
        response = await client.post(
            "http://localhost:8000/api/v1/search/semantic",
            json={
                "query": query,
                "type": "chat",
                "limit": 10
            }
        )
        return response.json()

# AI 问答
async def ask_question(question: str):
    async with httpx.AsyncClient() as client:
        response = await client.post(
            f"http://localhost:8000/api/v1/search/ask?question={question}"
        )
        return response.json()
```

### JavaScript 示例

```javascript
// 语义搜索
async function searchChats(query) {
  const response = await fetch('http://localhost:8000/api/v1/search/semantic', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({
      query: query,
      type: 'chat',
      limit: 10
    })
  });
  return await response.json();
}

// AI 问答
async function askQuestion(question) {
  const response = await fetch(
    `http://localhost:8000/api/v1/search/ask?question=${encodeURIComponent(question)}`,
    { method: 'POST' }
  );
  return await response.json();
}
```

## 工作原理

### 语义搜索流程

1. 用户输入搜索查询
2. 从数据库获取相关文档（聊天记录/客户/案例）
3. 调用 DeepSeek API 进行语义理解和匹配
4. 返回最相关的结果，按相关度排序

### AI 问答流程

1. 用户提出问题
2. 获取相关上下文（最近的聊天记录和客户信息）
3. 构建提示词，包含上下文和问题
4. 调用 DeepSeek API 生成回答
5. 返回 AI 回答

## 成本估算

DeepSeek V4 API 定价：
- 聊天补全：约 ¥1-2/百万 tokens
- 文本嵌入：约 ¥0.1/百万 tokens

**预估月费用**：
- 每天 100 次搜索：约 ¥10-20/月
- 每天 50 次问答：约 ¥20-30/月
- **总计**：约 ¥30-50/月

## 优化建议

### 1. 缓存策略

对于相同的查询，可以缓存结果：

```python
from functools import lru_cache

@lru_cache(maxsize=100)
async def cached_search(query: str, search_type: str):
    # 搜索逻辑
    pass
```

### 2. 批量处理

对于大量文档，可以分批处理：

```python
# 每次处理 50 个文档
batch_size = 50
for i in range(0, len(documents), batch_size):
    batch = documents[i:i+batch_size]
    results = await deepseek_service.semantic_search(query, batch)
```

### 3. 降级方案

如果 API 不可用，可以使用关键词搜索作为降级：

```python
try:
    results = await deepseek_service.semantic_search(query, documents)
except Exception:
    # 降级到关键词搜索
    results = keyword_search(query, documents)
```

## 故障排查

### 1. API Key 错误

**错误**: `ValueError: DeepSeek API Key 未配置`

**解决**: 检查 `.env` 文件中的 `DEEPSEEK_API_KEY` 是否正确配置

### 2. 网络超时

**错误**: `httpx.TimeoutException`

**解决**: 
- 检查网络连接
- 增加超时时间（在 `ai_service.py` 中修改 `timeout` 参数）

### 3. API 限流

**错误**: `429 Too Many Requests`

**解决**:
- 降低请求频率
- 实现请求队列和重试机制
- 升级 API 套餐

## 下一步开发

- [ ] 实现搜索结果缓存
- [ ] 添加搜索历史记录
- [ ] 优化提示词工程
- [ ] 实现向量数据库（Milvus）集成
- [ ] 添加搜索结果评分和反馈机制
