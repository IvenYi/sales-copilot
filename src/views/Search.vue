<template>
  <div class="space-y-6 animate-fade-in">
    <!-- Header -->
    <div>
      <h1 class="text-4xl font-display font-bold text-gray-900 mb-2">智能搜索</h1>
      <p class="text-gray-600">使用语义搜索快速找到聊天记录和案例</p>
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
        />
        <button
          @click="handleSearch"
          class="absolute right-3 top-1/2 transform -translate-y-1/2 px-8 py-3 bg-gradient-to-r from-primary-500 to-accent-500 text-white rounded-xl hover:shadow-lg transition-all font-semibold"
        >
          搜索
        </button>
      </div>

      <!-- Quick Filters -->
      <div class="flex gap-3 mt-6">
        <button
          v-for="filter in quickFilters"
          :key="filter.id"
          @click="applyFilter(filter)"
          class="px-4 py-2 rounded-xl border border-gray-200 hover:border-primary-400 hover:bg-primary-50 transition-all text-sm"
        >
          {{ filter.label }}
        </button>
      </div>
    </div>

    <!-- Search Results -->
    <div v-if="searchResults.length > 0" class="space-y-4">
      <div class="flex items-center justify-between">
        <h2 class="text-2xl font-display font-semibold text-gray-900">
          搜索结果 <span class="text-primary-600">({{ searchResults.length }})</span>
        </h2>
        <div class="flex gap-2">
          <button
            v-for="tab in resultTabs"
            :key="tab.id"
            @click="activeResultTab = tab.id"
            :class="resultTabClass(tab.id)"
          >
            {{ tab.label }}
          </button>
        </div>
      </div>

      <!-- Chat Results -->
      <div v-if="activeResultTab === 'chat'" class="space-y-4">
        <div
          v-for="result in filteredChatResults"
          :key="result.id"
          class="glass-card p-6 hover:shadow-xl transition-all cursor-pointer"
        >
          <div class="flex items-start justify-between mb-3">
            <div class="flex items-center gap-3">
              <div class="w-10 h-10 rounded-full bg-gradient-to-br from-primary-400 to-accent-400 flex items-center justify-center text-white font-semibold">
                {{ result.customer.charAt(0) }}
              </div>
              <div>
                <h3 class="font-semibold text-gray-900">{{ result.customer }}</h3>
                <p class="text-sm text-gray-500">{{ result.date }}</p>
              </div>
            </div>
            <span class="text-xs px-3 py-1 rounded-full bg-blue-100 text-blue-700 font-medium">
              相关度: {{ result.relevance }}%
            </span>
          </div>
          <p class="text-gray-800 leading-relaxed" v-html="highlightText(result.content)"></p>
          <div class="flex gap-2 mt-4">
            <span
              v-for="tag in result.tags"
              :key="tag"
              class="text-xs px-2 py-1 rounded-lg bg-gray-100 text-gray-600"
            >
              {{ tag }}
            </span>
          </div>
        </div>
      </div>

      <!-- Case Results -->
      <div v-if="activeResultTab === 'cases'" class="grid grid-cols-1 md:grid-cols-2 gap-4">
        <div
          v-for="result in filteredCaseResults"
          :key="result.id"
          class="glass-card p-6 hover:shadow-xl transition-all cursor-pointer"
        >
          <div class="flex items-start justify-between mb-3">
            <h3 class="font-semibold text-gray-900 text-lg">{{ result.title }}</h3>
            <span class="text-xs px-3 py-1 rounded-full bg-green-100 text-green-700 font-medium">
              {{ result.relevance }}%
            </span>
          </div>
          <p class="text-sm text-gray-600 mb-4">{{ result.description }}</p>
          <div class="flex items-center justify-between">
            <div class="flex gap-2">
              <span class="text-xs px-2 py-1 rounded-lg bg-secondary-100 text-secondary-700">
                {{ result.category }}
              </span>
              <span class="text-xs px-2 py-1 rounded-lg bg-primary-100 text-primary-700">
                {{ result.industry }}
              </span>
            </div>
            <span class="text-xs text-gray-500">{{ result.date }}</span>
          </div>
        </div>
      </div>
    </div>

    <!-- Empty State -->
    <div v-else class="glass-card p-16 text-center">
      <Search :size="64" class="mx-auto text-gray-300 mb-4" />
      <h3 class="text-xl font-display font-semibold text-gray-900 mb-2">开始搜索</h3>
      <p class="text-gray-600">输入关键词或问题，使用AI语义搜索找到相关内容</p>
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { Search, Sparkles } from 'lucide-vue-next'

const searchQuery = ref('')
const activeResultTab = ref('chat')
const searchResults = ref([])

const quickFilters = [
  { id: 1, label: '最近一周', query: '最近一周的对话' },
  { id: 2, label: 'AEC-Q100', query: 'AEC-Q100相关' },
  { id: 3, label: '失效分析', query: '失效分析案例' },
  { id: 4, label: '报价相关', query: '报价和价格' }
]

const resultTabs = [
  { id: 'chat', label: '聊天记录' },
  { id: 'cases', label: '案例库' }
]

const mockChatResults = [
  {
    id: 1,
    type: 'chat',
    customer: '深圳XX科技',
    date: '2024-05-06',
    content: '你好，我们公司有一批<mark>芯片引脚发黑</mark>的问题，需要做<mark>失效分析</mark>，能否提供报价？',
    tags: ['失效分析', '芯片'],
    relevance: 95
  },
  {
    id: 2,
    type: 'chat',
    customer: '上海YY电子',
    date: '2024-05-05',
    content: '我们需要做<mark>AEC-Q100认证</mark>，请问你们有相关的测试能力吗？周期大概多久？',
    tags: ['AEC-Q100', '认证'],
    relevance: 88
  },
  {
    id: 3,
    type: 'chat',
    customer: '北京ZZ汽车',
    date: '2024-05-03',
    content: '上次的<mark>连接器失效分析</mark>报告收到了，分析得很详细，我们还有一批新的样品需要测试。',
    tags: ['失效分析', '连接器'],
    relevance: 82
  }
]

const mockCaseResults = [
  {
    id: 1,
    type: 'case',
    title: '某汽车芯片引脚氧化失效分析',
    description: '针对车规级芯片引脚发黑氧化问题，通过SEM、EDS等手段进行了深入分析，确定了失效机理。',
    category: '失效分析',
    industry: '汽车',
    date: '2024-03-15',
    relevance: 92
  },
  {
    id: 2,
    type: 'case',
    title: 'AEC-Q100 Grade 1认证测试',
    description: '完成了某MCU芯片的AEC-Q100 Grade 1全套认证测试，包括高温存储、温度循环等项目。',
    category: 'AEC-Q100',
    industry: '汽车',
    date: '2024-02-20',
    relevance: 87
  },
  {
    id: 3,
    type: 'case',
    title: '连接器接触不良失效分析',
    description: '针对汽车连接器接触不良问题，通过金相分析和电镜观察，找到了根本原因。',
    category: '失效分析',
    industry: '汽车',
    date: '2024-01-10',
    relevance: 79
  }
]

const filteredChatResults = computed(() => {
  return searchResults.value.filter(r => r.type === 'chat')
})

const filteredCaseResults = computed(() => {
  return searchResults.value.filter(r => r.type === 'case')
})

const resultTabClass = (tabId) => {
  const baseClass = 'px-4 py-2 rounded-xl transition-all text-sm font-medium'
  if (activeResultTab.value === tabId) {
    return `${baseClass} bg-primary-100 text-primary-700`
  }
  return `${baseClass} text-gray-600 hover:bg-gray-100`
}

const handleSearch = () => {
  if (!searchQuery.value.trim()) return

  // 模拟搜索结果
  searchResults.value = [...mockChatResults, ...mockCaseResults]
}

const applyFilter = (filter) => {
  searchQuery.value = filter.query
  handleSearch()
}

const highlightText = (text) => {
  return text
}
</script>

<style scoped>
:deep(mark) {
  @apply bg-primary-200 text-primary-900 px-1 rounded;
}
</style>
