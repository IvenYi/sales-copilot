<template>
  <div class="space-y-6 animate-fade-in">
    <!-- Header -->
    <div class="flex items-center justify-between">
      <div>
        <h1 class="text-4xl font-display font-bold text-gray-900 mb-2">案例知识库</h1>
        <p class="text-gray-600">管理和检索历史案例，快速找到相似案例</p>
      </div>
      <button class="glass-card px-6 py-3 hover:shadow-xl transition-all duration-300 flex items-center gap-2 group">
        <Plus :size="20" class="group-hover:rotate-90 transition-transform duration-300" />
        <span class="font-semibold">上传案例</span>
      </button>
    </div>

    <!-- Search and Filters -->
    <div class="glass-card p-6">
      <div class="flex flex-col md:flex-row gap-4 mb-4">
        <div class="flex-1 relative">
          <Search :size="20" class="absolute left-4 top-1/2 transform -translate-y-1/2 text-gray-400" />
          <input
            v-model="searchQuery"
            type="text"
            placeholder="搜索案例标题、描述、关键词..."
            class="w-full pl-12 pr-4 py-3 rounded-xl border border-gray-200 focus:border-primary-400 focus:ring-2 focus:ring-primary-100 outline-none transition-all"
          />
        </div>
        <button class="px-6 py-3 bg-gradient-to-r from-primary-500 to-accent-500 text-white rounded-xl hover:shadow-lg transition-all font-semibold">
          搜索
        </button>
      </div>

      <div class="flex flex-wrap gap-3">
        <select
          v-model="filterIndustry"
          class="px-4 py-2 rounded-xl border border-gray-200 focus:border-primary-400 focus:ring-2 focus:ring-primary-100 outline-none transition-all text-sm"
        >
          <option value="">所有行业</option>
          <option value="汽车">汽车</option>
          <option value="电子">电子</option>
          <option value="医疗">医疗</option>
        </select>
        <select
          v-model="filterCategory"
          class="px-4 py-2 rounded-xl border border-gray-200 focus:border-primary-400 focus:ring-2 focus:ring-primary-100 outline-none transition-all text-sm"
        >
          <option value="">所有类型</option>
          <option value="失效分析">失效分析</option>
          <option value="可靠性测试">可靠性测试</option>
          <option value="AEC-Q100">AEC-Q100</option>
          <option value="EMC测试">EMC测试</option>
        </select>
        <select
          v-model="filterProduct"
          class="px-4 py-2 rounded-xl border border-gray-200 focus:border-primary-400 focus:ring-2 focus:ring-primary-100 outline-none transition-all text-sm"
        >
          <option value="">所有产品</option>
          <option value="芯片">芯片</option>
          <option value="连接器">连接器</option>
          <option value="PCB">PCB</option>
          <option value="传感器">传感器</option>
        </select>
      </div>
    </div>

    <!-- Stats -->
    <div class="grid grid-cols-1 md:grid-cols-4 gap-6">
      <div class="glass-card p-6">
        <div class="flex items-center gap-3 mb-2">
          <FolderOpen :size="20" class="text-primary-500" />
          <span class="text-sm text-gray-500">总案例数</span>
        </div>
        <p class="text-3xl font-display font-bold text-gray-900">156</p>
      </div>
      <div class="glass-card p-6">
        <div class="flex items-center gap-3 mb-2">
          <TrendingUp :size="20" class="text-green-500" />
          <span class="text-sm text-gray-500">本月新增</span>
        </div>
        <p class="text-3xl font-display font-bold text-gray-900">12</p>
      </div>
      <div class="glass-card p-6">
        <div class="flex items-center gap-3 mb-2">
          <Star :size="20" class="text-yellow-500" />
          <span class="text-sm text-gray-500">精选案例</span>
        </div>
        <p class="text-3xl font-display font-bold text-gray-900">28</p>
      </div>
      <div class="glass-card p-6">
        <div class="flex items-center gap-3 mb-2">
          <Eye :size="20" class="text-secondary-500" />
          <span class="text-sm text-gray-500">本月浏览</span>
        </div>
        <p class="text-3xl font-display font-bold text-gray-900">342</p>
      </div>
    </div>

    <!-- Cases Grid -->
    <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
      <div
        v-for="caseItem in filteredCases"
        :key="caseItem.id"
        class="glass-card p-6 hover:shadow-xl transition-all cursor-pointer group"
      >
        <div class="flex items-start justify-between mb-4">
          <div :class="categoryIconClass(caseItem.category)">
            <FileText :size="20" />
          </div>
          <button class="opacity-0 group-hover:opacity-100 transition-opacity">
            <Star :size="18" class="text-gray-400 hover:text-yellow-500 transition-colors" />
          </button>
        </div>

        <h3 class="text-lg font-semibold text-gray-900 mb-2 group-hover:text-primary-600 transition-colors">
          {{ caseItem.title }}
        </h3>
        <p class="text-sm text-gray-600 mb-4 line-clamp-2">{{ caseItem.description }}</p>

        <div class="flex flex-wrap gap-2 mb-4">
          <span class="text-xs px-2 py-1 rounded-lg bg-secondary-100 text-secondary-700">
            {{ caseItem.industry }}
          </span>
          <span class="text-xs px-2 py-1 rounded-lg bg-primary-100 text-primary-700">
            {{ caseItem.category }}
          </span>
          <span class="text-xs px-2 py-1 rounded-lg bg-gray-100 text-gray-600">
            {{ caseItem.product }}
          </span>
        </div>

        <div class="flex items-center justify-between pt-4 border-t border-gray-100">
          <div class="flex items-center gap-2 text-xs text-gray-500">
            <Calendar :size="14" />
            <span>{{ caseItem.date }}</span>
          </div>
          <div class="flex items-center gap-2 text-xs text-gray-500">
            <Eye :size="14" />
            <span>{{ caseItem.views }} 次浏览</span>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import {
  Plus,
  Search,
  FolderOpen,
  TrendingUp,
  Star,
  Eye,
  FileText,
  Calendar
} from 'lucide-vue-next'

const searchQuery = ref('')
const filterIndustry = ref('')
const filterCategory = ref('')
const filterProduct = ref('')

const cases = ref([
  {
    id: 1,
    title: '某汽车芯片引脚氧化失效分析',
    description: '针对车规级MCU芯片引脚发黑氧化问题，通过SEM、EDS、金相分析等手段进行了深入分析，确定了失效机理为电化学腐蚀。',
    industry: '汽车',
    category: '失效分析',
    product: '芯片',
    date: '2024-03-15',
    views: 45
  },
  {
    id: 2,
    title: 'AEC-Q100 Grade 1认证测试完整案例',
    description: '完成了某32位MCU芯片的AEC-Q100 Grade 1全套认证测试，包括高温存储、温度循环、HTOL等所有项目。',
    industry: '汽车',
    category: 'AEC-Q100',
    product: '芯片',
    date: '2024-02-20',
    views: 68
  },
  {
    id: 3,
    title: '汽车连接器接触不良失效分析',
    description: '针对某汽车连接器在使用过程中出现的接触不良问题，通过金相分析和电镜观察，找到了根本原因。',
    industry: '汽车',
    category: '失效分析',
    product: '连接器',
    date: '2024-01-10',
    views: 32
  },
  {
    id: 4,
    title: 'PCB板焊点开裂失效分析',
    description: '某电子产品PCB板在温度循环测试中出现焊点开裂，通过切片分析确定了失效模式。',
    industry: '电子',
    category: '失效分析',
    product: 'PCB',
    date: '2024-03-01',
    views: 28
  },
  {
    id: 5,
    title: '车规级传感器可靠性测试',
    description: '完成了某压力传感器的全套可靠性测试，包括温度循环、振动、冲击等项目。',
    industry: '汽车',
    category: '可靠性测试',
    product: '传感器',
    date: '2024-02-15',
    views: 41
  },
  {
    id: 6,
    title: '电源模块EMC测试案例',
    description: '某电源模块的电磁兼容性测试，包括辐射发射、传导发射、抗扰度等项目。',
    industry: '电子',
    category: 'EMC测试',
    product: '芯片',
    date: '2024-01-25',
    views: 36
  },
  {
    id: 7,
    title: 'LED灯珠光衰失效分析',
    description: '针对某LED灯珠在使用过程中出现的光衰问题进行了深入分析。',
    industry: '电子',
    category: '失效分析',
    product: '芯片',
    date: '2024-03-08',
    views: 22
  },
  {
    id: 8,
    title: '医疗器械连接器可靠性测试',
    description: '完成了某医疗器械连接器的插拔寿命、接触电阻等可靠性测试。',
    industry: '医疗',
    category: '可靠性测试',
    product: '连接器',
    date: '2024-02-28',
    views: 19
  },
  {
    id: 9,
    title: '车载摄像头模组失效分析',
    description: '某车载摄像头模组在高温环境下出现图像异常，通过分析确定了失效原因。',
    industry: '汽车',
    category: '失效分析',
    product: '传感器',
    date: '2024-03-12',
    views: 51
  }
])

const filteredCases = computed(() => {
  return cases.value.filter(caseItem => {
    const matchSearch = !searchQuery.value ||
      caseItem.title.includes(searchQuery.value) ||
      caseItem.description.includes(searchQuery.value)

    const matchIndustry = !filterIndustry.value || caseItem.industry === filterIndustry.value
    const matchCategory = !filterCategory.value || caseItem.category === filterCategory.value
    const matchProduct = !filterProduct.value || caseItem.product === filterProduct.value

    return matchSearch && matchIndustry && matchCategory && matchProduct
  })
})

const categoryIconClass = (category) => {
  const baseClass = 'w-12 h-12 rounded-xl flex items-center justify-center'
  const colorMap = {
    '失效分析': 'bg-red-100 text-red-600',
    '可靠性测试': 'bg-blue-100 text-blue-600',
    'AEC-Q100': 'bg-green-100 text-green-600',
    'EMC测试': 'bg-purple-100 text-purple-600'
  }
  return `${baseClass} ${colorMap[category] || 'bg-gray-100 text-gray-600'}`
}
</script>

<style scoped>
.line-clamp-2 {
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}
</style>
