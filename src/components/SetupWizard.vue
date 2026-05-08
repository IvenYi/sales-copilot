<template>
  <div v-if="showWizard" class="fixed inset-0 bg-black/50 backdrop-blur-sm z-50 flex items-center justify-center p-4">
    <div class="glass-card max-w-2xl w-full p-8 animate-fade-in">
      <!-- Header -->
      <div class="text-center mb-8">
        <div class="w-20 h-20 rounded-full bg-gradient-to-br from-primary-400 to-accent-400 flex items-center justify-center mx-auto mb-4">
          <Sparkles :size="40" class="text-white" />
        </div>
        <h1 class="text-3xl font-display font-bold text-gray-900 mb-2">欢迎使用销售助手</h1>
        <p class="text-gray-600">首次使用需要简单配置，只需 2 分钟</p>
      </div>

      <!-- Step Indicator -->
      <div class="flex items-center justify-center gap-2 mb-8">
        <div class="flex items-center gap-2">
          <div class="w-8 h-8 rounded-full bg-primary-500 text-white flex items-center justify-center font-semibold">1</div>
          <span class="text-sm font-semibold text-gray-900">配置 AI</span>
        </div>
        <div class="w-12 h-0.5 bg-gray-300"></div>
        <div class="flex items-center gap-2">
          <div class="w-8 h-8 rounded-full bg-gray-300 text-gray-600 flex items-center justify-center font-semibold">2</div>
          <span class="text-sm text-gray-600">开始使用</span>
        </div>
      </div>

      <!-- Content -->
      <div class="space-y-6">
        <!-- Why we need this -->
        <div class="p-4 rounded-xl bg-blue-50 border border-blue-200">
          <div class="flex gap-3">
            <Info :size="20" class="text-blue-600 flex-shrink-0 mt-0.5" />
            <div class="text-sm text-blue-900">
              <p class="font-semibold mb-1">为什么需要配置 API Key？</p>
              <p class="text-blue-800">销售助手使用 DeepSeek AI 提供智能搜索功能，帮助您快速找到客户信息和聊天记录。配置后即可使用所有智能功能。</p>
            </div>
          </div>
        </div>

        <!-- API Key Input -->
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
              @keyup.enter="testAndSave"
            />
            <button
              @click="showApiKey = !showApiKey"
              class="px-4 py-3 border border-gray-200 rounded-xl hover:bg-gray-50 transition-all"
              :disabled="isTesting || isSaving"
            >
              <component :is="showApiKey ? EyeOff : Eye" :size="18" />
            </button>
          </div>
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

        <!-- How to get API Key -->
        <div class="p-4 rounded-xl bg-gray-50 border border-gray-200">
          <p class="font-semibold text-gray-900 mb-2">如何获取 API Key？</p>
          <ol class="list-decimal list-inside space-y-1 text-sm text-gray-700">
            <li>访问 <a href="https://platform.deepseek.com" target="_blank" class="text-primary-600 hover:underline">DeepSeek 官网</a></li>
            <li>注册并登录账号（支持微信/手机号）</li>
            <li>进入"API Keys"页面</li>
            <li>点击"创建新的 API Key"</li>
            <li>复制生成的 Key 并粘贴到上方输入框</li>
          </ol>
        </div>

        <!-- Action Buttons -->
        <div class="flex gap-3">
          <button
            @click="skipSetup"
            class="px-6 py-3 border border-gray-200 rounded-xl hover:bg-gray-50 transition-all font-semibold text-gray-700"
            :disabled="isTesting || isSaving"
          >
            稍后配置
          </button>
          <button
            @click="testAndSave"
            :disabled="!apiKeyInput || isTesting || isSaving"
            class="flex-1 px-8 py-3 bg-gradient-to-r from-primary-500 to-accent-500 text-white rounded-xl hover:shadow-lg transition-all font-semibold flex items-center justify-center gap-2 disabled:opacity-50 disabled:cursor-not-allowed"
          >
            <component :is="isTesting || isSaving ? RefreshCw : Zap" :size="18" :class="{ 'animate-spin': isTesting || isSaving }" />
            <span>{{ isTesting ? '测试中...' : isSaving ? '保存中...' : '测试并保存' }}</span>
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import {
  Sparkles,
  Info,
  Eye,
  EyeOff,
  CheckCircle,
  XCircle,
  Zap,
  RefreshCw
} from 'lucide-vue-next'

const emit = defineEmits(['complete', 'skip'])

const showWizard = ref(false)
const apiKeyInput = ref('')
const showApiKey = ref(false)
const isTesting = ref(false)
const isSaving = ref(false)
const testResult = ref(null)

onMounted(async () => {
  await checkConfiguration()
})

const checkConfiguration = async () => {
  try {
    const response = await fetch('http://localhost:8000/api/v1/settings')
    if (response.ok) {
      const data = await response.json()
      // Show wizard if API key is not configured
      if (!data.deepseek_api_key_configured) {
        showWizard.value = true
      }
    } else {
      // If backend is not available, don't show wizard
      console.warn('Backend not available')
    }
  } catch (error) {
    console.error('Failed to check configuration:', error)
  }
}

const testAndSave = async () => {
  if (!apiKeyInput.value) return

  // Step 1: Test API Key
  isTesting.value = true
  testResult.value = null

  try {
    const testResponse = await fetch(`http://localhost:8000/api/v1/settings/test-api-key?api_key=${encodeURIComponent(apiKeyInput.value)}`, {
      method: 'POST'
    })
    const testData = await testResponse.json()
    testResult.value = testData

    if (!testData.valid) {
      isTesting.value = false
      return
    }

    // Step 2: Save API Key if test passed
    isTesting.value = false
    isSaving.value = true

    const saveResponse = await fetch('http://localhost:8000/api/v1/settings', {
      method: 'PUT',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        deepseek_api_key: apiKeyInput.value
      })
    })

    if (saveResponse.ok) {
      // Wait a moment to show success message
      setTimeout(() => {
        showWizard.value = false
        emit('complete')
      }, 1500)
    } else {
      testResult.value = {
        valid: false,
        message: '保存失败，请重试'
      }
      isSaving.value = false
    }
  } catch (error) {
    testResult.value = {
      valid: false,
      message: '连接失败：无法连接到服务器'
    }
    isTesting.value = false
    isSaving.value = false
  }
}

const skipSetup = () => {
  showWizard.value = false
  emit('skip')
}
</script>
