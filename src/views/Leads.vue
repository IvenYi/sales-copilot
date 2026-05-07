<template>
  <div class="space-y-6 animate-fade-in">
    <!-- Header -->
    <div class="flex items-center justify-between">
      <div>
        <h1 class="text-4xl font-display font-bold text-gray-900 mb-2">线索雷达</h1>
        <p class="text-gray-600">实时监控各渠道的潜在客户信息</p>
      </div>
      <div class="flex items-center gap-3">
        <button class="glass-card px-4 py-2 hover:shadow-lg transition-all flex items-center gap-2">
          <Settings :size="18" />
          <span>配置监控</span>
        </button>
        <button class="glass-card px-4 py-2 hover:shadow-lg transition-all flex items-center gap-2">
          <RefreshCw :size="18" />
          <span>刷新</span>
        </button>
      </div>
    </div>

    <!-- Stats -->
    <div class="grid grid-cols-1 md:grid-cols-4 gap-6">
      <div class="glass-card p-6">
        <div class="flex items-center justify-between mb-2">
          <span class="text-sm text-gray-500">今日新增</span>
          <TrendingUp :size="20" class="text-green-500" />
        </div>
        <p class="text-3xl font-display font-bold text-gray-900">8</p>
        <p class="text-xs text-green-600 mt-1">+5 vs 昨天</p>
      </div>
      <div class="glass-card p-6">
        <div class="flex items-center justify-between mb-2">
          <span class="text-sm text-gray-500">本周累计</span>
          <Calendar :size="20" class="text-primary-500" />
        </div>
        <p class="text-3xl font-display font-bold text-gray-900">32</p>
        <p class="text-xs text-gray-600 mt-1">+12% vs 上周</p>
      </div>
      <div class="glass-card p-6">
        <div class="flex items-center justify-between mb-2">
          <span class="text-sm text-gray-500">高优先级</span>
          <AlertCircle :size="20" class="text-accent-500" />
        </div>
        <p class="text-3xl font-display font-bold text-gray-900">5</p>
        <p class="text-xs text-accent-600 mt-1">需立即跟进</p>
      </div>
      <div class="glass-card p-6">
        <div class="flex items-center justify-between mb-2">
          <span class="text-sm text-gray-500">转化率</span>
          <Target :size="20" class="text-secondary-500" />
        </div>
        <p class="text-3xl font-display font-bold text-gray-900">18%</p>
        <p class="text-xs text-gray-600 mt-1">线索→客户</p>
      </div>
    </div>

    <!-- Filters -->
    <div class="glass-card p-6">
      <div class="flex flex-wrap gap-3">
        <button
          v-for="source in sources"
          :key="source.id"
          @click="toggleSource(source.id)"
          :class="sourceButtonClass(source.id)"
        >
          <component :is="source.icon" :size="16" />
          <span>{{ source.label }}</span>
          <span class="ml-1 text-xs opacity-75">({{ source.count }})</span>
        </button>
      </div>
    </div>

    <!-- Leads List -->
    <div class="space-y-4">
      <div
        v-for="lead in filteredLeads"
        :key="lead.id"
        class="glass-card p-6 hover:shadow-xl transition-all"
      >
        <div class="flex items-start justify-between mb-4">
          <div class="flex items-start gap-4 flex-1">
            <div :class="sourceIconClass(lead.source)">
              <component :is="getSourceIcon(lead.source)" :size="20" />
            </div>
            <div class="flex-1">
              <div class="flex items-center gap-3 mb-2">
                <h3 class="text-lg font-semibold text-gray-900">{{ lead.title }}</h3>
                <span :class="priorityBadgeClass(lead.priority)">
                  {{ getPriorityText(lead.priority) }}
                </span>
              </div>
              <p class="text-gray-600 mb-3">{{ lead.description }}</p>
              <div class="flex items-center gap-4 text-sm text-gray-500">
                <div class="flex items-center gap-1">
                  <User :size="14" />
                  <span>{{ lead.user }}</span>
                </div>
                <div class="flex items-center gap-1">
                  <Clock :size="14" />
                  <span>{{ lead.time }}</span>
                </div>
                <div class="flex items-center gap-1">
                  <MapPin :size="14" />
                  <span>{{ lead.location }}</span>
                </div>
              </div>
            </div>
          </div>
          <div class="flex flex-col gap-2">
            <button class="px-4 py-2 bg-gradient-to-r from-primary-500 to-accent-500 text-white rounded-xl hover:shadow-lg transition-all text-sm font-semibold">
              立即跟进
            </button>
            <button class="px-4 py-2 border border-gray-200 rounded-xl hover:bg-gray-50 transition-all text-sm">
              查看详情
            </button>
          </div>
        </div>
        <div class="flex items-center gap-2">
          <span
            v-for="tag in lead.tags"
            :key="tag"
            class="text-xs px-2 py-1 rounded-lg bg-gray-100 text-gray-600"
          >
            {{ tag }}
          </span>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import {
  Settings,
  RefreshCw,
  TrendingUp,
  Calendar,
  AlertCircle,
  Target,
  User,
  Clock,
  MapPin,
  MessageSquare,
  ShoppingCart,
  Building,
  Video
} from 'lucide-vue-next'

const selectedSources = ref(['all'])

const sources = [
  { id: 'all', label: '全部', icon: Target, count: 32 },
  { id: 'zhihu', label: '知乎', icon: MessageSquare, count: 12 },
  { id: 'xiaohongshu', label: '小红书', icon: MessageSquare, count: 8 },
  { id: 'bidding', label: '招投标', icon: ShoppingCart, count: 7 },
  { id: 'company', label: '企业变更', icon: Building, count: 5 }
]

const leads = ref([
  {
    id: 1,
    source: 'zhihu',
    title: '某芯片引脚发黑是怎么回事？',
    description: '我们公司生产的车规级芯片在使用过程中出现引脚发黑的现象，想找专业的第三方机构做失效分析，有推荐的吗？',
    user: '张工',
    time: '2小时前',
    location: '深圳',
    priority: 'high',
    tags: ['失效分析', '芯片', '车规级']
  },
  {
    id: 2,
    source: 'bidding',
    title: '某汽车主机厂零部件可靠性测试服务采购',
    description: '采购汽车零部件可靠性测试服务，包括温度循环、振动测试、盐雾测试等项目，预算50万。',
    user: '采购部',
    time: '5小时前',
    location: '上海',
    priority: 'high',
    tags: ['招投标', '可靠性测试', '汽车']
  },
  {
    id: 3,
    source: 'xiaohongshu',
    title: '推荐靠谱的AEC-Q100检测机构',
    description: '我们公司要做AEC-Q100认证，有没有靠谱的第三方检测机构推荐？最好在华南地区。',
    user: '李经理',
    time: '8小时前',
    location: '广州',
    priority: 'medium',
    tags: ['AEC-Q100', '认证', '第三方检测']
  },
  {
    id: 4,
    source: 'company',
    title: '深圳XX新能源科技有限公司',
    description: '新注册企业，经营范围包括：新能源汽车零部件研发、生产、销售。注册资本5000万。',
    user: '工商信息',
    time: '1天前',
    location: '深圳',
    priority: 'medium',
    tags: ['新注册', '新能源', '汽车零部件']
  },
  {
    id: 5,
    source: 'zhihu',
    title: '连接器接触不良如何分析？',
    description: '我们的汽车连接器在使用中出现接触不良的问题，想了解一下失效分析的流程和费用。',
    user: '王工',
    time: '1天前',
    location: '北京',
    priority: 'low',
    tags: ['连接器', '失效分析', '汽车']
  },
  {
    id: 6,
    source: 'bidding',
    title: '某电子厂EMC测试服务采购',
    description: '采购电磁兼容性测试服务，包括辐射发射、传导发射等项目。',
    user: '采购部',
    time: '2天前',
    location: '苏州',
    priority: 'medium',
    tags: ['招投标', 'EMC', '电子']
  }
])

const filteredLeads = computed(() => {
  if (selectedSources.value.includes('all')) {
    return leads.value
  }
  return leads.value.filter(lead => selectedSources.value.includes(lead.source))
})

const toggleSource = (sourceId) => {
  if (sourceId === 'all') {
    selectedSources.value = ['all']
  } else {
    const index = selectedSources.value.indexOf('all')
    if (index > -1) {
      selectedSources.value.splice(index, 1)
    }

    const sourceIndex = selectedSources.value.indexOf(sourceId)
    if (sourceIndex > -1) {
      selectedSources.value.splice(sourceIndex, 1)
      if (selectedSources.value.length === 0) {
        selectedSources.value = ['all']
      }
    } else {
      selectedSources.value.push(sourceId)
    }
  }
}

const sourceButtonClass = (sourceId) => {
  const baseClass = 'flex items-center gap-2 px-4 py-2 rounded-xl transition-all text-sm font-medium'
  if (selectedSources.value.includes(sourceId) || selectedSources.value.includes('all')) {
    return `${baseClass} bg-primary-100 text-primary-700 border-2 border-primary-300`
  }
  return `${baseClass} border border-gray-200 text-gray-600 hover:bg-gray-50`
}

const sourceIconClass = (source) => {
  const baseClass = 'w-12 h-12 rounded-xl flex items-center justify-center'
  const colorMap = {
    zhihu: 'bg-blue-100 text-blue-600',
    xiaohongshu: 'bg-red-100 text-red-600',
    bidding: 'bg-green-100 text-green-600',
    company: 'bg-purple-100 text-purple-600'
  }
  return `${baseClass} ${colorMap[source]}`
}

const getSourceIcon = (source) => {
  const iconMap = {
    zhihu: MessageSquare,
    xiaohongshu: MessageSquare,
    bidding: ShoppingCart,
    company: Building
  }
  return iconMap[source]
}

const priorityBadgeClass = (priority) => {
  const baseClass = 'text-xs px-3 py-1 rounded-full font-medium'
  const colorMap = {
    high: 'bg-accent-100 text-accent-700',
    medium: 'bg-primary-100 text-primary-700',
    low: 'bg-gray-100 text-gray-700'
  }
  return `${baseClass} ${colorMap[priority]}`
}

const getPriorityText = (priority) => {
  const textMap = {
    high: '高优先级',
    medium: '中优先级',
    low: '低优先级'
  }
  return textMap[priority]
}
</script>
