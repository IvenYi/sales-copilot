# Sales Copilot Backend

基于 FastAPI 的销售助手后端 API。

## 快速开始

### 1. 安装依赖

```bash
cd backend
pip install -r requirements.txt
```

### 2. 配置环境变量

复制 `.env.example` 为 `.env` 并修改配置：

```bash
cp .env.example .env
```

### 3. 启动服务

```bash
python run.py
```

服务将在 `http://localhost:8000` 启动。

### 4. 查看 API 文档

访问 `http://localhost:8000/api/v1/docs` 查看自动生成的 API 文档。

## 项目结构

```
backend/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI 应用入口
│   ├── config.py            # 配置文件
│   ├── database.py          # 数据库连接
│   ├── models/              # 数据库模型
│   │   ├── customer.py
│   │   ├── chat.py
│   │   ├── case.py
│   │   └── lead.py
│   ├── schemas/             # Pydantic 模型
│   │   ├── customer.py
│   │   ├── chat.py
│   │   ├── case.py
│   │   └── lead.py
│   └── api/                 # API 路由
│       ├── customers.py
│       ├── chats.py
│       ├── cases.py
│       └── leads.py
├── run.py                   # 启动脚本
├── requirements.txt         # 依赖
└── .env.example            # 环境变量示例
```

## API 端点

### 客户管理
- `GET /api/v1/customers` - 获取客户列表
- `GET /api/v1/customers/{id}` - 获取客户详情
- `POST /api/v1/customers` - 创建客户
- `PUT /api/v1/customers/{id}` - 更新客户
- `DELETE /api/v1/customers/{id}` - 删除客户

### 聊天记录
- `GET /api/v1/customers/{id}/chats` - 获取客户聊天记录
- `POST /api/v1/customers/{id}/chats` - 创建聊天记录

### 案例管理
- `GET /api/v1/cases` - 获取案例列表
- `GET /api/v1/cases/{id}` - 获取案例详情
- `POST /api/v1/cases` - 创建案例

### 线索管理
- `GET /api/v1/leads` - 获取线索列表
- `POST /api/v1/leads` - 创建线索
- `PUT /api/v1/leads/{id}` - 更新线索

## 数据库

使用 SQLite 数据库，数据文件为 `sales_copilot.db`。

首次启动时会自动创建所有表。

## 开发

### 添加新的 API 端点

1. 在 `app/models/` 中创建数据库模型
2. 在 `app/schemas/` 中创建 Pydantic 模型
3. 在 `app/api/` 中创建路由
4. 在 `app/api/__init__.py` 中注册路由
