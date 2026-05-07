# 销售助手 - Sales Copilot

一个专为第三方检测销售打造的智能CRM系统，帮助管理客户、搜索聊天记录、发现潜在客户。

## ✨ 特色

- 🚀 **零配置数据库** - 使用 SQLite，无需安装 PostgreSQL
- 🤖 **AI 驱动** - DeepSeek V4 语义搜索
- 💻 **本地运行** - 数据完全本地，隐私安全
- 📱 **响应式设计** - 适配各种屏幕尺寸
- 🎨 **优雅界面** - 温暖专业的设计风格

## 功能特性

- 📊 **仪表盘** - 客户概览、今日线索、待跟进提醒
- 👥 **客户管理** - 完整的客户信息管理和跟进记录
- 💬 **聊天记录** - 微信聊天记录管理和语义搜索
- 🔍 **智能搜索** - AI驱动的语义搜索，快速找到相关信息
- 🎯 **线索雷达** - 从知乎、小红书、招投标等渠道获取潜在客户
- 📚 **案例知识库** - 按行业/产品/类型分类的案例管理

## 技术栈

- **前端框架**: Vue 3 + Vite
- **UI样式**: Tailwind CSS
- **后端框架**: FastAPI (Python)
- **数据库**: SQLite（零配置）
- **AI能力**: DeepSeek V4 API
- **图标**: Lucide Vue Next
- **路由**: Vue Router
- **状态管理**: Pinia

## 快速开始

### 1. 安装依赖

```bash
npm install
```

### 2. 启动开发服务器

```bash
npm run dev
```

应用将在 `http://localhost:3000` 启动，浏览器会自动打开。

### 3. 构建生产版本

```bash
npm run build
```

构建后的文件将在 `dist` 目录中。

### 4. 预览生产版本

```bash
npm run preview
```

## 项目结构

```
sales-copilot/
├── src/
│   ├── components/          # 可复用组件
│   │   ├── Sidebar.vue
│   │   ├── StatCard.vue
│   │   ├── LeadCard.vue
│   │   ├── CustomerCard.vue
│   │   └── ...
│   ├── views/              # 页面组件
│   │   ├── Dashboard.vue
│   │   ├── Customers.vue
│   │   ├── CustomerDetail.vue
│   │   ├── Search.vue
│   │   ├── Leads.vue
│   │   └── Cases.vue
│   ├── router/             # 路由配置
│   │   └── index.js
│   ├── App.vue             # 根组件
│   ├── main.js             # 入口文件
│   └── style.css           # 全局样式
├── index.html
├── package.json
├── vite.config.js
├── tailwind.config.js
└── postcss.config.js
```

## 设计特色

- 🎨 **温暖专业** - 柔和的琥珀色和靛蓝色配色，专业但不冷冰冰
- ✨ **流动光效** - 背景中的柔和渐变光晕，营造流动感
- 🎭 **优雅字体** - Playfair Display + DM Sans 字体组合
- 🌊 **流畅动画** - 页面切换和悬浮效果的流畅过渡
- 💎 **毛玻璃效果** - 现代感的半透明卡片设计

## 下一步开发

### 后端集成
- [ ] 连接 FastAPI 后端
- [ ] 实现用户认证
- [ ] 集成 DeepSeek API 进行语义搜索
- [ ] 微信聊天记录导入功能

### 数据持久化
- [ ] PostgreSQL 数据库集成
- [ ] Milvus 向量数据库集成
- [ ] 文件上传和管理

### 高级功能
- [ ] 实时通知
- [ ] 数据导出
- [ ] 报表生成
- [ ] 移动端适配

## 本地部署说明

这个应用设计为在本地运行，数据存储在本地，保护客户隐私：

1. 确保已安装 Node.js (v16+)
2. 运行 `npm install` 安装依赖
3. 运行 `npm run dev` 启动应用
4. 在浏览器中访问 `http://localhost:3000`

## 许可证

MIT License
