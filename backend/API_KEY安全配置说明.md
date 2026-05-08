# API Key 安全配置说明

## ✅ 当前配置状态

你的 DeepSeek API 已经配置成功并测试通过！

- **API Key**: `sk-e91bd9b...` ✅
- **API Base**: `https://api.deepseek.com/v1` ✅
- **测试结果**: 成功调用 API ✅

## 🔒 API Key 安全说明

### 为什么不能提交到 Git？

API Key 是敏感信息，如果提交到 Git：
- ❌ 任何能访问代码仓库的人都能看到你的 API Key
- ❌ 他们可以用你的 Key 调用 API，产生费用
- ❌ 如果代码开源，全世界都能看到你的 Key

### 已经做好的安全措施 ✅

1. **`.env` 文件已在 `.gitignore` 中**
   ```
   backend/.gitignore 包含：
   .env
   ```
   这意味着 `.env` 文件**不会**被 Git 追踪和提交。

2. **`.env.example` 作为模板**
   ```
   backend/.env.example 包含：
   DEEPSEEK_API_KEY=your_api_key_here
   ```
   这个文件**会**被提交到 Git，但只包含示例值。

## 📋 不同环境的配置方法

### 1. 本地开发环境（你的电脑）

**当前配置** - 已完成 ✅
```bash
backend/.env
DEEPSEEK_API_KEY=sk-e91bd9b5bc9b4a76989f208edee3a05b
```

### 2. 团队成员的电脑

当其他人克隆你的代码时：

```bash
# 1. 克隆代码
git clone <your-repo>

# 2. 复制环境变量模板
cd backend
cp .env.example .env

# 3. 编辑 .env，填入自己的 API Key
notepad .env
```

### 3. 生产服务器部署

如果将来部署到服务器，有几种方式配置：

#### 方式 A：手动创建 .env 文件（推荐）

```bash
# SSH 登录服务器后
cd /path/to/sales-copilot/backend
nano .env
# 粘贴配置，保存
```

#### 方式 B：使用环境变量

```bash
# 在服务器上设置环境变量
export DEEPSEEK_API_KEY=sk-xxx
export DEEPSEEK_API_BASE=https://api.deepseek.com/v1

# 或者在启动脚本中
DEEPSEEK_API_KEY=sk-xxx python run.py
```

## 🔍 验证配置

### 检查 .env 是否被 Git 追踪

```bash
git status

# 应该看不到 .env 文件
# 如果看到了，说明配置有问题
```

### 检查 .gitignore 是否生效

```bash
cat backend/.gitignore | grep .env

# 应该输出：
# .env
```

### 测试 API 连接

```bash
cd backend
venv\Scripts\python.exe test_deepseek.py

# 应该看到：
# Testing DeepSeek API connection...
# SUCCESS! Chat completion works!
```

## 📝 最佳实践

### ✅ 应该做的

1. **永远不要**将真实的 API Key 写在代码中
2. **永远不要**提交 `.env` 文件到 Git
3. **定期轮换** API Key（每 3-6 个月）
4. **使用不同的 Key** 用于开发和生产环境
5. **限制 API Key 权限**（如果平台支持）

### ❌ 不应该做的

1. ❌ 在代码中硬编码 API Key
2. ❌ 在 README 或文档中写真实的 Key
3. ❌ 通过聊天工具发送 API Key
4. ❌ 截图时包含 API Key
5. ❌ 将 `.env` 添加到 Git

## 🚨 如果不小心泄露了 API Key

1. **立即撤销** 旧的 API Key
2. **生成新的** API Key
3. **更新** 所有环境的配置
4. **检查** API 使用记录，确认没有异常调用

## ✅ 总结

你的配置已经完全正确：

1. ✅ API Key 配置在 `.env` 文件中
2. ✅ `.env` 已在 `.gitignore` 中，不会被提交
3. ✅ DeepSeek API 测试通过
4. ✅ 可以安全地提交代码到 Git

**你可以放心地使用 `git add` 和 `git commit`，`.env` 文件不会被包含在内！**
