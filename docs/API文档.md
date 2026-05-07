# API 接口文档

## 基础信息

- **Base URL**: `http://localhost:8000/api/v1`
- **认证方式**: JWT Token
- **数据格式**: JSON

## 认证

所有需要认证的接口需要在 Header 中携带 Token：

```
Authorization: Bearer <token>
```

## 1. 客户管理 API

### 1.1 获取客户列表

**接口**: `GET /customers`

**查询参数**:
```json
{
  "page": 1,
  "page_size": 20,
  "search": "关键词",
  "industry": "汽车",
  "status": "跟进中"
}
```

**响应示例**:
```json
{
  "code": 200,
  "data": {
    "total": 128,
    "items": [
      {
        "id": 1,
        "name": "深圳XX科技有限公司",
        "contact_person": "张经理",
        "phone": "138****8888",
        "email": "zhang@example.com",
        "industry": "汽车",
        "status": "跟进中",
        "estimated_value": 500000,
        "tags": ["AEC-Q100", "失效分析"],
        "last_contact_at": "2024-05-06T10:30:00",
        "created_at": "2024-03-01T09:00:00"
      }
    ]
  }
}
```

### 1.2 获取客户详情

**接口**: `GET /customers/{id}`

**响应示例**:
```json
{
  "code": 200,
  "data": {
    "id": 1,
    "name": "深圳XX科技有限公司",
    "contact_person": "张经理",
    "phone": "138****8888",
    "email": "zhang@example.com",
    "company_address": "深圳市南山区",
    "industry": "汽车",
    "status": "跟进中",
    "estimated_value": 500000,
    "source": "知乎",
    "tags": ["AEC-Q100", "失效分析"],
    "notes": "重点客户，需要尽快跟进",
    "created_at": "2024-03-01T09:00:00",
    "updated_at": "2024-05-06T10:30:00",
    "last_contact_at": "2024-05-06T10:30:00"
  }
}
```

### 1.3 创建客户

**接口**: `POST /customers`

**请求体**:
```json
{
  "name": "深圳XX科技有限公司",
  "contact_person": "张经理",
  "phone": "13800138000",
  "email": "zhang@example.com",
  "company_address": "深圳市南山区",
  "industry": "汽车",
  "status": "潜在客户",
  "estimated_value": 500000,
  "source": "知乎",
  "tags": ["AEC-Q100", "失效分析"],
  "notes": "从知乎获取的线索"
}
```

### 1.4 更新客户

**接口**: `PUT /customers/{id}`

**请求体**: 同创建客户

### 1.5 删除客户

**接口**: `DELETE /customers/{id}`

## 2. 聊天记录 API

### 2.1 获取客户聊天记录

**接口**: `GET /customers/{customer_id}/chats`

**查询参数**:
```json
{
  "page": 1,
  "page_size": 50,
  "start_date": "2024-01-01",
  "end_date": "2024-05-08"
}
```

**响应示例**:
```json
{
  "code": 200,
  "data": {
    "total": 156,
    "items": [
      {
        "id": 1,
        "customer_id": 1,
        "sender": "张经理",
        "content": "你好，我们公司有一批芯片需要做失效分析",
        "message_type": "text",
        "timestamp": "2024-05-06T14:30:00",
        "created_at": "2024-05-06T14:30:00"
      }
    ]
  }
}
```

## 3. 智能搜索 API

### 3.1 语义搜索

**接口**: `POST /search/semantic`

**请求体**:
```json
{
  "query": "这个客户之前问过什么产品？",
  "type": "chat",
  "limit": 10
}
```

**响应示例**:
```json
{
  "code": 200,
  "data": {
    "results": [
      {
        "id": 1,
        "customer": "深圳XX科技",
        "content": "你好，我们公司有一批芯片引脚发黑的问题...",
        "relevance": 0.95,
        "timestamp": "2024-05-06T14:30:00"
      }
    ]
  }
}
```

## 4. 线索雷达 API

### 4.1 获取线索列表

**接口**: `GET /leads`

**查询参数**:
```json
{
  "page": 1,
  "page_size": 20,
  "source": "zhihu",
  "priority": "high",
  "status": "new"
}
```

**响应示例**:
```json
{
  "code": 200,
  "data": {
    "total": 32,
    "items": [
      {
        "id": 1,
        "source": "zhihu",
        "title": "某芯片引脚发黑是怎么回事？",
        "description": "我们公司生产的车规级芯片...",
        "url": "https://zhihu.com/question/xxx",
        "user_name": "张工",
        "location": "深圳",
        "priority": "high",
        "status": "new",
        "tags": ["失效分析", "芯片"],
        "created_at": "2024-05-08T10:00:00"
      }
    ]
  }
}
```

## 5. 案例库 API

### 5.1 获取案例列表

**接口**: `GET /cases`

**查询参数**:
```json
{
  "page": 1,
  "page_size": 20,
  "industry": "汽车",
  "category": "失效分析",
  "product": "芯片"
}
```

**响应示例**:
```json
{
  "code": 200,
  "data": {
    "total": 156,
    "items": [
      {
        "id": 1,
        "title": "某汽车芯片引脚氧化失效分析",
        "description": "针对车规级MCU芯片引脚发黑氧化问题...",
        "industry": "汽车",
        "category": "失效分析",
        "product": "芯片",
        "tags": ["失效分析", "芯片", "车规级"],
        "views": 45,
        "created_at": "2024-03-15T09:00:00"
      }
    ]
  }
}
```

## 6. 微信同步 API

### 6.1 手动同步

**接口**: `POST /sync/wechat`

**请求体**:
```json
{
  "directory": "D:\\微信备份\\"
}
```

**响应示例**:
```json
{
  "code": 200,
  "data": {
    "status": "success",
    "imported_count": 156,
    "duration": "2分15秒"
  }
}
```

### 6.2 获取同步历史

**接口**: `GET /sync/history`

**响应示例**:
```json
{
  "code": 200,
  "data": {
    "items": [
      {
        "id": 1,
        "status": "success",
        "description": "手动同步完成",
        "count": 156,
        "duration": "2分15秒",
        "created_at": "2024-05-08T14:30:00"
      }
    ]
  }
}
```

## 7. 系统设置 API

### 7.1 获取配置

**接口**: `GET /settings`

**响应示例**:
```json
{
  "code": 200,
  "data": {
    "sync_directory": "D:\\微信备份\\",
    "auto_sync": false,
    "sync_interval": 15,
    "ai_model": "deepseek-v4",
    "api_key": "sk-***"
  }
}
```

### 7.2 更新配置

**接口**: `PUT /settings`

**请求体**:
```json
{
  "sync_directory": "D:\\微信备份\\",
  "auto_sync": true,
  "sync_interval": 15,
  "ai_model": "deepseek-v4",
  "api_key": "sk-xxx"
}
```

## 错误码说明

| 错误码 | 说明 |
|--------|------|
| 200 | 成功 |
| 400 | 请求参数错误 |
| 401 | 未授权 |
| 403 | 禁止访问 |
| 404 | 资源不存在 |
| 500 | 服务器错误 |
