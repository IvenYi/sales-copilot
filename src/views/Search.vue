<template>
  <div class="space-y-6 animate-fade-in">
    <!-- Header -->
    <div>
      <h1 class="text-4xl font-display font-bold text-gray-900 mb-2">智能搜索</h1>
      <p class="text-gray-600">使用 AI 语义搜索快速找到聊天记录、客户和案例</p>
    </div>

    <!-- API Key Warning -->
    <div v-if="!isApiKeyConfigured" class="glass-card p-6 border-2 border-yellow-200 bg-yellow-50">
      <div class="flex items-center gap-3">
        <AlertCircle :size="24" class="text-yellow-600" />
        <div class="flex-1">
          <p class="font-semibold text-yellow-900">AI 功能未配置</p>
          <p class="text-sm text-yellow-800">请先在系统设置中配置 DeepSeek API Key 以使用智能搜索功能</p>
        </div>
        <router-link
          to="/settings"
          class="px-4 py-2 bg-yellow-600 text-white rounded-xl hover:bg-yellow-700 transition-all font-semibold"
        >
          前往设置
        </router-link>
      </div>
    </div>

    <!-- Search Box -->
    <div class="glass-card p-8">
      <div class="relative">
        <Sparkles :size="24" class="absolute left-6 top-1/2 transform -translate-y-1/2 text-primary-500" />
        <input
          v-model="searchQuery"
          @keyup.enter="handleSearch"
          type="text"
          placeholder="试试问：这个客户之前问过什么产品？或者：有没有类似的芯片引脚发黑案例？"
          class="w-full pl-16 pr-32 py-6 text-lg rounded-2xl border-2 border-gray-200 focus:border-primary-400 focus:ring-4 focus:ring-primary-100 outline-none transition-all"
          :disabled="isSearching || !isApiKeyConfigured"
        />
        <button
          @click="handleSearch"
          :disabled="isSearching || !searchQuery.trim() || !isApiKeyConfigured"
          class="absolute right-3 top-1/2 transform -translate-y-1/2 px-8 py-3 bg-gradient-to-r from-primary-500 to-accent-500 text-white rounded-xl hover:shadow-lg transition-all font-semibold disabled:opacity-50 disabled:cursor-not-allowed flex items-center gap-2"
        >
          <component :is="isSearching ? RefreshCw : Search" :size="18" :class="{ 'animate-spin': isSearching }" />
          <span>{{ isSearching ? '搜索中...' : '搜索' }}</span>
        </button>
      </div>

      <!-- Search Type Tabs -->
      <div class="flex gap-3 mt-6">
        <button
          v-for="type in searchTypes"
          :key="type.id"
          @click="activeSearchType = type.id"
          :class="searchTypeClass(type.id)"
        >
          <component :is="type.icon" :size="16" />
          <span>{{ type.label }}</span>
        </button>
      </div>

      <!-- Quick Filters -->
      <div class="flex gap-3 mt-4">
        <button
          v-for="filter in quickFilters"
          :key="filter.id"
          @click="applyFilter(filter)"
          class="px-4 py-2 rounded-xl border border-gray-200 hover:border-primary-400 hover:bg-primary-50 transition-all text-sm"
          :disabled="!isApiKeyConfigured"
        >
          {{ filter.label }}
        </button>
      </div>
    </div>

    <!-- AI Ask Mode -->
    <div v-if="showAskMode" class="glass-card p-8">
      <div class="flex items-center gap-3 mb-4">
        <div class="w-10 h-10 rounded-full bg-purple-100 flex items-center justify-center">
          <Sparkles :size="20" class="text-purple-600" />
        </div>
        <div>
          <h3 class="font-semibold text-gray-900">AI 智能问答</h3>
          <p class="text-sm text-gray-600">基于您的数据，AI 为您解答</p>
        </div>
      </div>

      <div v-if="aiAnswer" class="p-4 rounded-xl bg-purple-50 border border-purple-200">
        <p class="text-gray-800 leading-relaxed whitespace-pre-wrap">{{ aiAnswer }}</p>
      </div>

      <button
        @click="handleAskAI"
        :disabled="isAsking || !searchQuery.trim()"
        class="mt-4 px-6 py-3 bg-gradient-to-r from-purple-500 to-pink-500 text-white rounded-xl hover:shadow-lg transition-all font-semibold disabled:opacity-50 flex items-center gap-2"
      >
        <component :is="isAsking ? RefreshCw : MessageSquare" :size="18" :class="{ 'animate-spin': isAsking }" />
        <span>{{ isAsking ? 'AI 思考中...' : '让 AI 回答' }}</span>
      </button>
    </div>

    <!-- Search Results -->
    <div v-if="searchResults.length > 0" class="space-y-4">
      <div class="flex items-center justify-between">
        <h2 class="text-2xl font-display font-semibold text-gray-900">
          搜索结果 <span class="text-primary-600">({{ searchResults.length }})</span>
        </h2>
      </div>

      <!-- Chat Results -->
      <div v-if="activeSearchType === 'chat'" class="space-y-4">
        <div
          v-for="result in searchResults"
          :key="result.id"
          class="glass-card p-6 hover:shadow-xl transition-all cursor-pointer"
          @click="viewChatDetail(result)"
        >
          <div class="flex items-start justify-between mb-3">
            <div class="flex items-center gap-3">
              <div class="w-10 h-10 rounded-full bg-gradient-to-br from-primary-400 to-accent-400 flex items-center justify-center text-white font-semibold">
                <MessageSquare :size="20" />
              </div>
              <div>
                <h3 class="font-semibold text-gray-900">聊天记录 #{{ result.id }}</h3>
                <p class="text-sm text-gray-500">{{ formatDate(result.metadata.timestamp) }}</p>
              </div>
            </div>
            <span class="text-xs px-3 py-1 rounded-full bg-blue-100 text-blue-700 font-medium">
              相关度: {{ Math.round(result.relevance * 100) }}%
            </span>
          </div>
          <p class="text-gray-800 leading-relaxed">{{ result.content }}</p>
        </div>
      </div>

      <!-- Customer Results -->
      <div v-if="activeSearchType === 'customer'" class="grid grid-cols-1 md:grid-cols-2 gap-4">
        <div
          v-for="result in searchResults"
          :key="result.id"
          class="glass-card p-6 hover:shadow-xl transition-all cursor-pointer"
          @click="viewCustomerDetail(result)"
        >
          <div class="flex items-start justify-between mb-3">
            <div class="flex items-center gap-3">
              <div class="w-12 h-12 rounded-full bg-gradient-to-br from-primary-400 to-accent-400 flex items-center justify-center text-white font-semibold text-lg">
                {{ result.metadata.name ? result.metadata.name.charAt(0) : '?' }}
              </div>
              <div>
                <h3 class="font-semibold text-gray-900 text-lg">{{ result.metadata.name }}</h3>
                <p class="text-sm text-gray-500">{{ result.metadata.industry || '未知行业' }}</p>
              </div>
            </div>
            <span class="text-xs px-3 py-1 rounded-full bg-green-100 text-green-700 font-medium">
              {{ Math.round(result.relevance * 100) }}%
            </span>
          </div>
          <p class="text-sm text-gray-600">{{ result.content }}</p>
        </div>
      </div>

      <!-- Case Results -->
      <div v-if="activeSearchType === 'case'" class="grid grid-cols-1 md:grid-cols-2 gap-4">
        <div
          v-for="result in searchResults"
          :key="result.id"
          class="glass-card p-6 hover:shadow-xl transition-all cursor-pointer"
          @click="viewCaseDetail(result)"
        >
          <div class="flex items-start justify-between mb-3">
            <h3 class="font-semibold text-gray-900 text-lg">{{ result.metadata.title }}</h3>
            <span class="text-xs px-3 py-1 rounded-full bg-purple-100 text-purple-700 font-medium">
              {{ Math.round(result.relevance * 100) }}%
            </span>
          </div>
          <p class="text-sm text-gray-600 mb-4">{{ result.content }}</p>
          <div class="flex items-center gap-2">
            <span class="text-xs px-2 py-1 rounded-lg bg-primary-100 text-primary-700">
              {{ result.metadata.industry || '未分类' }}
            </span>
          </div>
        </div>
      </div>
    </div>

    <!-- Empty State -->
    <div v-else-if="!isSearching && hasSearched" class="glass-card p-16 text-center">
      <Search :size="64" class="mx-auto text-gray-300 mb-4" />
      <h3 class="text-xl font-display font-semibold text-gray-900 mb-2">未找到相关结果</h3>
      <p class="text-gray-600">试试其他关键词或使用 AI 问答功能</p>
    </div>

    <!-- Initial Empty State -->
    <div v-else-if="!isSearching" class="glass-card p-16 text-center">
      <Search :size="64" class="mx-auto text-gray-300 mb-4" />
      <h3 class="text-xl font-display font-semibold text-gray-900 mb-2">开始搜索</h3>
      <p class="text-gray-600">输入关键词或问题，使用 AI 语义搜索找到相关内容</p>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import {
  Search,
  Sparkles,
  MessageSquare,
  Users,
  FolderOpen,
  RefreshCw,
  AlertCircle
} from 'lucide-vue-next'

const router = useRouter()

const searchQuery = ref('')
const activeSearchType = ref('chat')
const searchResults = ref([])
const isSearching = ref(false)
const isAsking = ref(false)
const hasSearched = ref(false)
const showAskMode = ref(false)
const aiAnswer = ref('')
const isApiKeyConfigured = ref(true)

const searchTypes = [
  { id: 'chat', label: '聊天记录', icon: MessageSquare },
  { id: 'customer', label: '客户信息', icon: Users },
  { id: 'case', label: '案例库', icon: FolderOpen }
]

const quickFilters = [
  { id: 1, label: '最近一周', query: '最近一周的对话' },
  { id: 2, label: 'AEC-Q100', query: 'AEC-Q100相关' },
  { id: 3, label: '失效分析', query: '失效分析案例' },
  { id: 4, label: '报价相关', query: '报价和价格' }
]

onMounted(async () => {
  await checkApiKeyStatus()
})

const checkApiKeyStatus = async () => {
  try {
    const response = await fetch('http://localhost:8000/api/v1/settings')
    if (response.ok) {
      const data = await response.json()
      isApiKeyConfigured.value = data.deepseek_api_key_configured
    }
  } catch (error) {
    console.error('Failed to check API key status:', error)
  }
}

const searchTypeClass = (typeId) => {
  const baseClass = 'px-4 py-2 rounded-xl transition-all text-sm font-medium flex items-center gap-2'
  if (activeSearchType.value === typeId) {
    return `${baseClass} bg-primary-100 text-primary-700`
  }
  return `${baseClass} text-gray-600 hover:bg-gray-100`
}

const handleSearch = async () => {
  if (!searchQuery.value.trim() || !isApiKeyConfigured.value) return

  isSearching.value = true
  hasSearched.value = true
  searchResults.value = []
  aiAnswer.value = ''

  try {
    const response = await fetch('http://localhost:8000/api/v1/search/semantic', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        query: searchQuery.value,
        type: activeSearchType.value,
        limit: 10
      })
    })

    if (response.ok) {
      const data = await response.json()
      searchResults.value = data.results
      showAskMode.value = true
    } else {
      const error = await response.json()
      alert(`搜索失败: ${error.detail}`)
    }
  } catch (error) {
    console.error('Search failed:', error)
    alert('搜索失败：无法连接到服务器')
  } finally {
    isSearching.value = false
  }
}

const handleAskAI = async () => {
  if (!searchQuery.value.trim()) return

  isAsking.value = true
  aiAnswer.value = ''

  try {
    const response = await fetch(`http://localhost:8000/api/v1/search/ask?question=${encodeURIComponent(searchQuery.value)}`, {
      method: 'POST'
    })

    if (response.ok) {
      const data = await response.json()
      aiAnswer.value = data.answer
    } else {
      const error = await response.json()
      alert(`AI 问答失败: ${error.detail}`)
    }
  } catch (error) {
    console.error('AI ask failed:', error)
    alert('AI 问答失败：无法连接到服务器')
  } finally {
    isAsking.value = false
  }
}

const applyFilter = (filter) => {
  searchQuery.value = filter.query
  handleSearch()
}

const formatDate = (timestamp) => {
  if (!timestamp) return '未知时间'
  const date = new Date(timestamp)
  return date.toLocaleString('zh-CN')
}

const viewChatDetail = (result) => {
  if (result.metadata.customer_id) {
    router.push(`/customers/${result.metadata.customer_id}`)
  }
}

const viewCustomerDetail = (result) => {
  router.push(`/customers/${result.id}`)
}

const viewCaseDetail = (result) => {
  console.log('View case:', result)
}
</script>
