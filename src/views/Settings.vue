<template>
  <div class="space-y-6 animate-fade-in">
    <!-- Header -->
    <div>
      <h1 class="text-4xl font-display font-bold text-gray-900 mb-2">系统设置</h1>
      <p class="text-gray-600">配置微信同步、数据管理等功能</p>
    </div>

    <!-- WeChat Sync Settings -->
    <div class="glass-card p-8">
      <div class="flex items-center gap-3 mb-6">
        <div class="w-12 h-12 rounded-xl bg-green-100 flex items-center justify-center">
          <MessageSquare :size="24" class="text-green-600" />
        </div>
        <div>
          <h2 class="text-2xl font-display font-semibold text-gray-900">微信聊天记录同步</h2>
          <p class="text-sm text-gray-600">配置微信聊天记录的导出和同步</p>
        </div>
      </div>

      <!-- Sync Directory -->
      <div class="space-y-4 mb-6">
        <div>
          <label class="block text-sm font-semibold text-gray-700 mb-2">
            同步目录
          </label>
          <div class="flex gap-3">
            <input
              v-model="syncDirectory"
              type="text"
              placeholder="D:\微信备份\"
              class="flex-1 px-4 py-3 rounded-xl border border-gray-200 focus:border-primary-400 focus:ring-2 focus:ring-primary-100 outline-none transition-all"
            />
            <button
              @click="selectDirectory"
              class="px-6 py-3 border border-gray-200 rounded-xl hover:bg-gray-50 transition-all flex items-center gap-2"
            >
              <FolderOpen :size="18" />
              <span>选择目录</span>
            </button>
          </div>
          <p class="text-xs text-gray-500 mt-2">
            请选择 WeChatMsg 导出的聊天记录目录
          </p>
        </div>

        <!-- Auto Sync Toggle -->
        <div class="flex items-center justify-between p-4 rounded-xl bg-gray-50">
          <div>
            <p class="font-semibold text-gray-900">自动同步</p>
            <p class="text-sm text-gray-600">检测到新文件时自动导入</p>
          </div>
          <button
            @click="autoSync = !autoSync"
            :class="toggleClass"
          >
            <div :class="toggleButtonClass"></div>
          </button>
        </div>

        <!-- Sync Interval -->
        <div v-if="autoSync">
          <label class="block text-sm font-semibold text-gray-700 mb-2">
            同步间隔
          </label>
          <select
            v-model="syncInterval"
            class="px-4 py-3 rounded-xl border border-gray-200 focus:border-primary-400 focus:ring-2 focus:ring-primary-100 outline-none transition-all"
          >
            <option value="5">每5分钟</option>
            <option value="15">每15分钟</option>
            <option value="30">每30分钟</option>
            <option value="60">每小时</option>
          </select>
        </div>
      </div>

      <!-- Manual Sync Button -->
      <div class="flex gap-3">
        <button
          @click="handleManualSync"
          :disabled="isSyncing"
          class="px-8 py-4 bg-gradient-to-r from-primary-500 to-accent-500 text-white rounded-xl hover:shadow-lg transition-all font-semibold flex items-center gap-3 disabled:opacity-50 disabled:cursor-not-allowed"
        >
          <RefreshCw :size="20" :class="{ 'animate-spin': isSyncing }" />
          <span>{{ isSyncing ? '同步中...' : '立即同步' }}</span>
        </button>
        <button
          class="px-6 py-4 border border-gray-200 rounded-xl hover:bg-gray-50 transition-all flex items-center gap-2"
        >
          <Download :size="18" />
          <span>下载 WeChatMsg 工具</span>
        </button>
      </div>
    </div>

    <!-- Sync History -->
    <div class="glass-card p-8">
      <h2 class="text-2xl font-display font-semibold text-gray-900 mb-6">同步历史</h2>

      <div class="space-y-3">
        <div
          v-for="record in syncHistory"
          :key="record.id"
          class="flex items-center justify-between p-4 rounded-xl hover:bg-white/60 transition-all"
        >
          <div class="flex items-center gap-4">
            <div :class="syncStatusIconClass(record.status)">
              <component :is="getSyncStatusIcon(record.status)" :size="16" />
            </div>
            <div>
              <p class="font-semibold text-gray-900">{{ record.description }}</p>
              <p class="text-sm text-gray-600">{{ record.time }}</p>
            </div>
          </div>
          <div class="text-right">
            <p class="text-sm font-semibold text-gray-900">{{ record.count }} 条记录</p>
            <p class="text-xs text-gray-500">{{ record.duration }}</p>
          </div>
        </div>
      </div>
    </div>

    <!-- Data Management -->
    <div class="glass-card p-8">
      <div class="flex items-center gap-3 mb-6">
        <div class="w-12 h-12 rounded-xl bg-blue-100 flex items-center justify-center">
          <Database :size="24" class="text-blue-600" />
        </div>
        <div>
          <h2 class="text-2xl font-display font-semibold text-gray-900">数据管理</h2>
          <p class="text-sm text-gray-600">管理本地数据和缓存</p>
        </div>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-3 gap-4">
        <div class="p-4 rounded-xl bg-gray-50">
          <p class="text-sm text-gray-600 mb-1">数据库大小</p>
          <p class="text-2xl font-display font-bold text-gray-900">128 MB</p>
        </div>
        <div class="p-4 rounded-xl bg-gray-50">
          <p class="text-sm text-gray-600 mb-1">聊天记录</p>
          <p class="text-2xl font-display font-bold text-gray-900">2,456 条</p>
        </div>
        <div class="p-4 rounded-xl bg-gray-50">
          <p class="text-sm text-gray-600 mb-1">文件缓存</p>
          <p class="text-2xl font-display font-bold text-gray-900">342 MB</p>
        </div>
      </div>

      <div class="flex gap-3 mt-6">
        <button class="px-6 py-3 border border-gray-200 rounded-xl hover:bg-gray-50 transition-all flex items-center gap-2">
          <Download :size="18" />
          <span>导出数据</span>
        </button>
        <button class="px-6 py-3 border border-red-200 text-red-600 rounded-xl hover:bg-red-50 transition-all flex items-center gap-2">
          <Trash2 :size="18" />
          <span>清除缓存</span>
        </button>
      </div>
    </div>

    <!-- AI Settings -->
    <div class="glass-card p-8">
      <div class="flex items-center gap-3 mb-6">
        <div class="w-12 h-12 rounded-xl bg-purple-100 flex items-center justify-center">
          <Sparkles :size="24" class="text-purple-600" />
        </div>
        <div>
          <h2 class="text-2xl font-display font-semibold text-gray-900">AI 配置</h2>
          <p class="text-sm text-gray-600">配置语义搜索和智能功能</p>
        </div>
      </div>

      <div class="space-y-4">
        <div>
          <label class="block text-sm font-semibold text-gray-700 mb-2">
            AI 模型选择
          </label>
          <select
            v-model="aiModel"
            class="w-full px-4 py-3 rounded-xl border border-gray-200 focus:border-primary-400 focus:ring-2 focus:ring-primary-100 outline-none transition-all"
          >
            <option value="deepseek-v4">DeepSeek V4（推荐）</option>
            <option value="deepseek-v3">DeepSeek V3</option>
            <option value="qwen">通义千问</option>
            <option value="kimi">Kimi</option>
          </select>
        </div>

        <div>
          <label class="block text-sm font-semibold text-gray-700 mb-2">
            API Key
          </label>
          <input
            v-model="apiKey"
            type="password"
            placeholder="输入 API Key"
            class="w-full px-4 py-3 rounded-xl border border-gray-200 focus:border-primary-400 focus:ring-2 focus:ring-primary-100 outline-none transition-all"
          />
          <p class="text-xs text-gray-500 mt-2">
            API Key 将加密存储在本地
          </p>
        </div>
      </div>

      <button class="mt-6 px-6 py-3 bg-gradient-to-r from-primary-500 to-accent-500 text-white rounded-xl hover:shadow-lg transition-all font-semibold">
        保存配置
      </button>
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import {
  MessageSquare,
  FolderOpen,
  RefreshCw,
  Download,
  Database,
  Trash2,
  Sparkles,
  CheckCircle,
  XCircle,
  Clock
} from 'lucide-vue-next'

const syncDirectory = ref('D:\\微信备份\\')
const autoSync = ref(false)
const syncInterval = ref('15')
const isSyncing = ref(false)
const aiModel = ref('deepseek-v4')
const apiKey = ref('')

const syncHistory = ref([
  {
    id: 1,
    status: 'success',
    description: '手动同步完成',
    time: '2024-05-08 14:30',
    count: 156,
    duration: '2分15秒'
  },
  {
    id: 2,
    status: 'success',
    description: '自动同步完成',
    time: '2024-05-08 10:00',
    count: 89,
    duration: '1分32秒'
  },
  {
    id: 3,
    status: 'failed',
    description: '同步失败：目录不存在',
    time: '2024-05-07 18:45',
    count: 0,
    duration: '-'
  }
])

const toggleClass = computed(() => {
  return autoSync.value
    ? 'w-14 h-8 rounded-full bg-primary-500 relative cursor-pointer transition-all'
    : 'w-14 h-8 rounded-full bg-gray-300 relative cursor-pointer transition-all'
})

const toggleButtonClass = computed(() => {
  return autoSync.value
    ? 'w-6 h-6 rounded-full bg-white absolute top-1 right-1 transition-all'
    : 'w-6 h-6 rounded-full bg-white absolute top-1 left-1 transition-all'
})

const selectDirectory = () => {
  // 这里将来会调用 Electron 的文件选择对话框
  alert('文件选择功能需要后端支持，将在下一版本实现')
}

const handleManualSync = async () => {
  isSyncing.value = true

  // 模拟同步过程
  setTimeout(() => {
    isSyncing.value = false
    syncHistory.value.unshift({
      id: Date.now(),
      status: 'success',
      description: '手动同步完成',
      time: new Date().toLocaleString('zh-CN'),
      count: Math.floor(Math.random() * 200) + 50,
      duration: `${Math.floor(Math.random() * 3) + 1}分${Math.floor(Math.random() * 60)}秒`
    })
  }, 3000)
}

const syncStatusIconClass = (status) => {
  const baseClass = 'w-8 h-8 rounded-lg flex items-center justify-center'
  const colorMap = {
    success: 'bg-green-100 text-green-600',
    failed: 'bg-red-100 text-red-600',
    pending: 'bg-yellow-100 text-yellow-600'
  }
  return `${baseClass} ${colorMap[status]}`
}

const getSyncStatusIcon = (status) => {
  const iconMap = {
    success: CheckCircle,
    failed: XCircle,
    pending: Clock
  }
  return iconMap[status]
}
</script>
