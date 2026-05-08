# 测试 DeepSeek API 集成

## 前提条件

1. 已获取 DeepSeek API Key
2. 已配置 `.env` 文件
3. 后端服务正在运行

## 测试步骤

### 1. 准备测试数据

首先创建一些测试数据（客户和聊天记录）：

```bash
# 创建客户
curl -X POST http://localhost:8000/api/v1/customers \
  -H "Content-Type: application/json" \
  -d '{
    "name": "深圳XX科技有限公司",
    "contact_person": "张经理",
    "phone": "13800138000",
    "industry": "汽车",
    "notes": "需要做芯片失效分析"
  }'

# 创建聊天记录
curl -X POST http://localhost:8000/api/v1/customers/1/chats \
  -H "Content-Type: application/json" \
  -d '{
    "customer_id": 1,
    "sender": "张经理",
    "content": "你好，我们公司有一批车规级芯片引脚发黑，需要做失效分析",
    "timestamp": "2024-05-08T10:00:00"
  }'
```

### 2. 测试语义搜索

#### 测试聊天记录搜索

```bash
curl -X POST http://localhost:8000/api/v1/search/semantic \
  -H "Content-Type: application/json" \
  -d '{
    "query": "哪个客户问过芯片的问题？",
    "type": "chat",
    "limit": 5
  }'
```

#### 测试客户搜索

```bash
curl -X POST http://localhost:8000/api/v1/search/semantic \
  -H "Content-Type: application/json" \
  -d '{
    "query": "汽车行业的客户",
    "type": "customer",
    "limit": 5
  }'
```

### 3. 测试 AI 问答

```bash
curl -X POST "http://localhost:8000/api/v1/search/ask?question=最近有哪些客户咨询过失效分析？"
```

### 4. 验证结果

检查返回的 JSON 数据：
- 是否包含相关结果
- 相关度评分是否合理
- AI 回答是否准确

## 预期结果

### 语义搜索响应示例

```json
{
  "query": "哪个客户问过芯片的问题？",
  "results": [
    {
      "id": 1,
      "type": "chat",
      "content": "张经理: 你好，我们公司有一批车规级芯片引脚发黑，需要做失效分析",
      "relevance": 1.0,
      "metadata": {
        "timestamp": "2024-05-08T10:00:00",
        "customer_id": 1
      }
    }
  ],
  "total": 1
}
```

### AI 问答响应示例

```json
{
  "question": "最近有哪些客户咨询过失效分析？",
  "answer": "根据最近的聊天记录，深圳XX科技有限公司的张经理咨询过芯片失效分析服务，他们有一批车规级芯片引脚发黑的问题需要分析。"
}
```

## 常见问题

### 1. API Key 未配置

**错误信息**:
```json
{
  "detail": "DeepSeek API Key 未配置"
}
```

**解决方法**:
1. 检查 `backend/.env` 文件
2. 确保 `DEEPSEEK_API_KEY` 已正确设置
3. 重启后端服务

### 2. 没有搜索结果

**可能原因**:
- 数据库中没有相关数据
- 查询词与数据内容差异太大

**解决方法**:
1. 先创建测试数据
2. 使用更具体的查询词
3. 检查数据库中的数据内容

### 3. API 调用失败

**错误信息**:
```json
{
  "detail": "搜索失败: ..."
}
```

**解决方法**:
1. 检查网络连接
2. 验证 API Key 是否有效
3. 查看后端日志获取详细错误信息

## 性能测试

### 测试搜索响应时间

```bash
time curl -X POST http://localhost:8000/api/v1/search/semantic \
  -H "Content-Type: application/json" \
  -d '{
    "query": "测试查询",
    "type": "chat",
    "limit": 10
  }'
```

**预期响应时间**: 1-3 秒

## 下一步

测试通过后，可以：
1. 在前端集成搜索功能
2. 优化搜索算法和提示词
3. 添加搜索结果缓存
4. 实现搜索历史记录
