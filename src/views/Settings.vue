<template>
  <div class="space-y-6 animate-fade-in">
    <!-- Header -->
    <div>
      <h1 class="text-4xl font-display font-bold text-gray-900 mb-2">系统设置</h1>
      <p class="text-gray-600">配置 AI 功能和微信同步</p>
    </div>

    <!-- API Key Configuration (Most Important) -->
    <div class="glass-card p-8">
      <div class="flex items-center gap-3 mb-6">
        <div class="w-12 h-12 rounded-xl bg-purple-100 flex items-center justify-center">
          <Sparkles :size="24" class="text-purple-600" />
        </div>
        <div>
          <h2 class="text-2xl font-display font-semibold text-gray-900">AI 智能配置</h2>
          <p class="text-sm text-gray-600">配置 DeepSeek API 以启用智能搜索功能</p>
        </div>
      </div>

      <!-- Configuration Status -->
      <div v-if="configStatus" class="mb-6 p-4 rounded-xl" :class="configStatus.configured ? 'bg-green-50 border border-green-200' : 'bg-yellow-50 border border-yellow-200'">
        <div class="flex items-center gap-3">
          <component :is="configStatus.configured ? CheckCircle : AlertCircle" :size="20" :class="configStatus.configured ? 'text-green-600' : 'text-yellow-600'" />
          <div>
            <p class="font-semibold" :class="configStatus.configured ? 'text-green-900' : 'text-yellow-900'">
              {{ configStatus.configured ? 'API Key 已配置' : 'API Key 未配置' }}
            </p>
            <p class="text-sm" :class="configStatus.configured ? 'text-green-700' : 'text-yellow-700'">
              {{ configStatus.configured ? `当前 Key: ${configStatus.preview}` : '请输入 DeepSeek API Key 以启用智能功能' }}
            </p>
          </div>
        </div>
      </div>

      <!-- API Key Input -->
      <div class="space-y-4">
        <div>
          <label class="block text-sm font-semibold text-gray-700 mb-2">
            DeepSeek API Key
            <span class="text-red-500">*</span>
          </label>
          <div class="flex gap-3">
            <input
              v-model="apiKeyInput"
              :type="showApiKey ? 'text' : 'password'"
              placeholder="sk-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
              class="flex-1 px-4 py-3 rounded-xl border border-gray-200 focus:border-primary-400 focus:ring-2 focus:ring-primary-100 outline-none transition-all"
              :disabled="isTesting || isSaving"
            />
            <button
              @click="showApiKey = !showApiKey"
              class="px-4 py-3 border border-gray-200 rounded-xl hover:bg-gray-50 transition-all"
              :disabled="isTesting || isSaving"
            >
              <component :is="showApiKey ? EyeOff : Eye" :size="18" />
            </button>
          </div>
          <p class="text-xs text-gray-500 mt-2">
            在 <a href="https://platform.deepseek.com/api_keys" target="_blank" class="text-primary-600 hover:underline">DeepSeek 官网</a> 获取 API Key
          </p>
        </div>

        <!-- Test Result -->
        <div v-if="testResult" class="p-4 rounded-xl" :class="testResult.valid ? 'bg-green-50 border border-green-200' : 'bg-red-50 border border-red-200'">
          <div class="flex items-center gap-3">
            <component :is="testResult.valid ? CheckCircle : XCircle" :size="20" :class="testResult.valid ? 'text-green-600' : 'text-red-600'" />
            <p :class="testResult.valid ? 'text-green-900' : 'text-red-900'">
              {{ testResult.message }}
            </p>
          </div>
        </div>

        <!-- Action Buttons -->
        <div class="flex gap-3">
          <button
            @click="testApiKey"
            :disabled="!apiKeyInput || isTesting || isSaving"
            class="px-6 py-3 border border-primary-500 text-primary-600 rounded-xl hover:bg-primary-50 transition-all font-semibold flex items-center gap-2 disabled:opacity-50 disabled:cursor-not-allowed"
          >
            <component :is="isTesting ? RefreshCw : Zap" :size="18" :class="{ 'animate-spin': isTesting }" />
            <span>{{ isTesting ? '测试中...' : '测试连接' }}</span>
          </button>
          <button
            @click="saveApiKey"
            :disabled="!apiKeyInput || isTesting || isSaving || (testResult && !testResult.valid)"
            class="px-8 py-3 bg-gradient-to-r from-primary-500 to-accent-500 text-white rounded-xl hover:shadow-lg transition-all font-semibold flex items-center gap-2 disabled:opacity-50 disabled:cursor-not-allowed"
          >
            <component :is="isSaving ? RefreshCw : Save" :size="18" :class="{ 'animate-spin': isSaving }" />
            <span>{{ isSaving ? '保存中...' : '保存配置' }}</span>
          </button>
        </div>
      </div>

      <!-- Help Text -->
      <div class="mt-6 p-4 rounded-xl bg-blue-50 border border-blue-200">
        <div class="flex gap-3">
          <Info :size="20" class="text-blue-600 flex-shrink-0 mt-0.5" />
          <div class="text-sm text-blue-900">
            <p class="font-semibold mb-1">如何获取 API Key？</p>
            <ol class="list-decimal list-inside space-y-1 text-blue-800">
              <li>访问 <a href="https://platform.deepseek.com" target="_blank" class="underline">DeepSeek 官网</a></li>
              <li>注册并登录账号</li>
              <li>进入"API Keys"页面</li>
              <li>点击"创建新的 API Key"</li>
              <li>复制生成的 Key 并粘贴到上方输入框</li>
            </ol>
          </div>
        </div>
      </div>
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
      <div class="space-y-4">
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

        <div class="flex gap-3">
          <button
            @click="saveSyncDirectory"
            :disabled="isSaving || isSyncing"
            class="px-6 py-3 bg-gradient-to-r from-primary-500 to-accent-500 text-white rounded-xl hover:shadow-lg transition-all font-semibold flex items-center gap-2 disabled:opacity-50"
          >
            <Save :size="18" />
            <span>保存同步目录</span>
          </button>
          <button
            @click="syncNow"
            :disabled="isSyncing || !syncDirectory"
            class="px-6 py-3 bg-gradient-to-r from-green-500 to-emerald-500 text-white rounded-xl hover:shadow-lg transition-all font-semibold flex items-center gap-2 disabled:opacity-50"
          >
            <component :is="isSyncing ? RefreshCw : RefreshCw" :size="18" :class="{ 'animate-spin': isSyncing }" />
            <span>{{ isSyncing ? '同步中...' : '立即同步' }}</span>
          </button>
        </div>

        <!-- Sync Result -->
        <div v-if="syncResult" class="mt-4 p-4 rounded-xl" :class="syncResult.success ? 'bg-green-50 border border-green-200' : 'bg-red-50 border border-red-200'">
          <div class="flex items-start gap-3">
            <component :is="syncResult.success ? CheckCircle : XCircle" :size="20" :class="syncResult.success ? 'text-green-600' : 'text-red-600'" class="flex-shrink-0 mt-0.5" />
            <div class="flex-1">
              <p class="font-semibold" :class="syncResult.success ? 'text-green-900' : 'text-red-900'">
                {{ syncResult.success ? '同步完成！' : '同步失败' }}
              </p>
              <div v-if="syncResult.success" class="text-sm text-green-800 mt-2 space-y-1">
                <p>扫描文件: {{ syncResult.total_files }} 个</p>
                <p>处理成功: {{ syncResult.processed_files }} 个</p>
                <p>导入消息: {{ syncResult.total_imported }} 条</p>
                <p>跳过消息: {{ syncResult.total_skipped }} 条（已存在）</p>
                <div v-if="syncResult.failed_files && syncResult.failed_files.length > 0" class="mt-2">
                  <p class="text-red-700 font-semibold">失败文件:</p>
                  <ul class="list-disc list-inside">
                    <li v-for="(fail, idx) in syncResult.failed_files" :key="idx" class="text-red-600">
                      {{ fail.file }}: {{ fail.error }}
                    </li>
                  </ul>
                </div>
              </div>
              <p v-else class="text-sm text-red-800 mt-1">{{ syncResult.message }}</p>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Success Toast -->
    <Transition name="slide-up">
      <div v-if="showSuccessToast" class="fixed bottom-8 right-8 bg-green-500 text-white px-6 py-4 rounded-xl shadow-lg flex items-center gap-3">
        <CheckCircle :size="20" />
        <span class="font-semibold">配置保存成功！</span>
      </div>
    </Transition>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import {
  Sparkles,
  MessageSquare,
  FolderOpen,
  Save,
  Eye,
  EyeOff,
  CheckCircle,
  XCircle,
  AlertCircle,
  Info,
  Zap,
  RefreshCw
} from 'lucide-vue-next'

const apiKeyInput = ref('')
const showApiKey = ref(false)
const syncDirectory = ref('D:\\微信备份\\')
const isTesting = ref(false)
const isSaving = ref(false)
const isSyncing = ref(false)
const testResult = ref(null)
const configStatus = ref(null)
const syncResult = ref(null)
const showSuccessToast = ref(false)

// Load current settings on mount
onMounted(async () => {
  await loadSettings()
})

const loadSettings = async () => {
  try {
    const response = await fetch('http://localhost:8000/api/v1/settings')
    if (response.ok) {
      const data = await response.json()
      configStatus.value = {
        configured: data.deepseek_api_key_configured,
        preview: data.deepseek_api_key_preview
      }
      if (data.wechat_sync_directory) {
        syncDirectory.value = data.wechat_sync_directory
      }
    }
  } catch (error) {
    console.error('Failed to load settings:', error)
  }
}

const testApiKey = async () => {
  if (!apiKeyInput.value) return

  isTesting.value = true
  testResult.value = null

  try {
    const response = await fetch(`http://localhost:8000/api/v1/settings/test-api-key?api_key=${encodeURIComponent(apiKeyInput.value)}`, {
      method: 'POST'
    })
    const data = await response.json()
    testResult.value = data
  } catch (error) {
    testResult.value = {
      valid: false,
      message: '测试失败：无法连接到服务器'
    }
  } finally {
    isTesting.value = false
  }
}

const saveApiKey = async () => {
  if (!apiKeyInput.value) return

  isSaving.value = true

  try {
    const response = await fetch('http://localhost:8000/api/v1/settings', {
      method: 'PUT',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        deepseek_api_key: apiKeyInput.value
      })
    })

    if (response.ok) {
      showSuccessToast.value = true
      setTimeout(() => {
        showSuccessToast.value = false
      }, 3000)

      // Reload settings
      await loadSettings()

      // Clear input
      apiKeyInput.value = ''
      testResult.value = null
    } else {
      alert('保存失败，请重试')
    }
  } catch (error) {
    alert('保存失败：无法连接到服务器')
  } finally {
    isSaving.value = false
  }
}

const saveSyncDirectory = async () => {
  isSaving.value = true

  try {
    const response = await fetch('http://localhost:8000/api/v1/settings', {
      method: 'PUT',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        wechat_sync_directory: syncDirectory.value
      })
    })

    if (response.ok) {
      showSuccessToast.value = true
      setTimeout(() => {
        showSuccessToast.value = false
      }, 3000)
    } else {
      alert('保存失败，请重试')
    }
  } catch (error) {
    alert('保存失败：无法连接到服务器')
  } finally {
    isSaving.value = false
  }
}

const syncNow = async () => {
  if (!syncDirectory.value) {
    alert('请先配置同步目录')
    return
  }

  isSyncing.value = true
  syncResult.value = null

  try {
    const response = await fetch('http://localhost:8000/api/v1/chats/sync', {
      method: 'POST'
    })

    if (response.ok) {
      const data = await response.json()
      syncResult.value = data
    } else {
      const error = await response.json()
      syncResult.value = {
        success: false,
        message: error.detail || '同步失败'
      }
    }
  } catch (error) {
    syncResult.value = {
      success: false,
      message: '网络错误，请检查后端服务'
    }
  } finally {
    isSyncing.value = false
  }
}
</script>

<style scoped>
.slide-up-enter-active,
.slide-up-leave-active {
  transition: all 0.3s ease;
}

.slide-up-enter-from {
  transform: translateY(100px);
  opacity: 0;
}

.slide-up-leave-to {
  transform: translateY(100px);
  opacity: 0;
}
</style>
