# DeepSeek V4 语义搜索 - 完整使用指南

## 🎯 功能概述

本项目已成功集成 DeepSeek V4 API，提供以下智能功能：

### 1. 语义搜索
- **聊天记录搜索**：用自然语言查找相关对话
- **客户搜索**：智能匹配客户信息
- **案例搜索**：快速找到相关案例

### 2. AI 问答助手
- 基于数据库内容回答问题
- 理解上下文，提供准确答案
- 支持复杂查询和分析

## 📋 配置步骤

### 步骤 1：获取 API Key

1. 访问 [DeepSeek 官网](https://platform.deepseek.com/)
2. 注册账号并登录
3. 进入 API Keys 页面
4. 创建新的 API Key
5. 复制 API Key（格式：`sk-xxxxx`）

### 步骤 2：配置环境变量

在 `backend` 目录下创建 `.env` 文件（或编辑现有文件）：

```bash
# 复制示例文件
cd backend
cp .env.example .env

# 编辑 .env 文件
notepad .env
```

修改以下配置：

```env
# DeepSeek API 配置
DEEPSEEK_API_KEY=sk-your-actual-api-key-here
DEEPSEEK_API_BASE=https://api.deepseek.com/v1
```

### 步骤 3：重启后端服务

```bash
# 停止当前服务（Ctrl+C）
# 重新启动
cd backend
venv\Scripts\python.exe run.py
```

## 🚀 快速开始

### 1. 创建测试数据

```bash
# 创建客户
curl -X POST http://localhost:8000/api/v1/customers \
  -H "Content-Type: application/json" \
  -d @backend/test_customer.json

# 创建聊天记录
curl -X POST http://localhost:8000/api/v1/customers/1/chats \
  -H "Content-Type: application/json" \
  -d "{\"customer_id\":1,\"sender\":\"张经理\",\"content\":\"你好，我们公司有一批车规级芯片引脚发黑，需要做失效分析\",\"timestamp\":\"2024-05-08T10:00:00\"}"
```

### 2. 测试语义搜索

#### 搜索聊天记录

```bash
curl -X POST http://localhost:8000/api/v1/search/semantic \
  -H "Content-Type: application/json" \
  -d "{\"query\":\"哪个客户问过芯片的问题？\",\"type\":\"chat\",\"limit\":5}"
```

#### 搜索客户

```bash
curl -X POST http://localhost:8000/api/v1/search/semantic \
  -H "Content-Type: application/json" \
  -d "{\"query\":\"汽车行业的客户\",\"type\":\"customer\",\"limit\":5}"
```

### 3. 测试 AI 问答

```bash
curl -X POST "http://localhost:8000/api/v1/search/ask?question=最近有哪些客户咨询过失效分析？"
```

## 📖 API 接口详解

### 接口 1：语义搜索

**端点**：`POST /api/v1/search/semantic`

**请求参数**：

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| query | string | 是 | 搜索查询文本 |
| type | string | 是 | 搜索类型：chat/customer/case |
| limit | integer | 否 | 返回结果数量（1-50，默认10） |

**请求示例**：

```json
{
  "query": "这个客户之前问过什么产品？",
  "type": "chat",
  "limit": 10
}
```

**响应示例**：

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

### 接口 2：AI 问答

**端点**：`POST /api/v1/search/ask`

**请求参数**：

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| question | string | 是 | 用户问题（query parameter） |

**请求示例**：

```bash
POST /api/v1/search/ask?question=最近有哪些重要客户？
```

**响应示例**：

```json
{
  "question": "最近有哪些重要客户？",
  "answer": "根据最近的数据，重要客户包括：\n1. 深圳XX科技有限公司 - 汽车行业\n需要做芯片失效分析服务。"
}
```

## 💻 前端集成示例

### Vue 3 + Composition API

```vue
<script setup>
import { ref } from 'vue'

const searchQuery = ref('')
const searchResults = ref([])
const loading = ref(false)

async function searchChats() {
  loading.value = true
  try {
    const response = await fetch('http://localhost:8000/api/v1/search/semantic', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        query: searchQuery.value,
        type: 'chat',
        limit: 10
      })
    })
    const data = await response.json()
    searchResults.value = data.results
  } catch (error) {
    console.error('搜索失败:', error)
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <div>
    <input v-model="searchQuery" placeholder="输入搜索内容..." />
    <button @click="searchChats" :disabled="loading">
      {{ loading ? '搜索中...' : '搜索' }}
    </button>
    
    <div v-for="result in searchResults" :key="result.id">
      <p>{{ result.content }}</p>
      <span>相关度: {{ result.relevance }}</span>
    </div>
  </div>
</template>
```

## 💰 成本估算

### DeepSeek V4 定价

- **聊天补全**：¥1-2 / 百万 tokens
- **文本嵌入**：¥0.1 / 百万 tokens

### 使用场景估算

| 场景 | 每日使用量 | 月费用估算 |
|------|-----------|-----------|
| 轻度使用 | 50次搜索 + 20次问答 | ¥10-20 |
| 中度使用 | 100次搜索 + 50次问答 | ¥30-50 |
| 重度使用 | 500次搜索 + 200次问答 | ¥100-150 |

## ⚠️ 常见问题

### 1. API Key 未配置

**错误信息**：
```json
{
  "detail": "DeepSeek API Key 未配置"
}
```

**解决方法**：
1. 检查 `backend/.env` 文件是否存在
2. 确认 `DEEPSEEK_API_KEY` 已正确设置
3. 重启后端服务

### 2. 搜索无结果

**可能原因**：
- 数据库中没有相关数据
- 查询词与数据内容差异太大

**解决方法**：
1. 先创建测试数据
2. 使用更具体的查询词

### 3. 网络超时

**解决方法**：
- 检查网络连接
- 增加超时时间（修改 `ai_service.py` 中的 `timeout` 参数）

## 📚 相关文档

- [DeepSeek 集成指南](backend/DeepSeek集成指南.md)
- [测试 DeepSeek 集成](backend/测试DeepSeek集成.md)
- [API 文档](http://localhost:8000/docs)
- [快速开始指南](快速开始.md)

---

**祝你使用愉快！如有问题，请查看文档或提交 Issue。**
