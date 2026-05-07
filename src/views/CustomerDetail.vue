<template>
  <div class="space-y-6 animate-fade-in">
    <!-- Back Button -->
    <button @click="goBack" class="flex items-center gap-2 text-gray-600 hover:text-gray-900 transition-colors">
      <ArrowLeft :size="20" />
      <span>返回客户列表</span>
    </button>

    <!-- Customer Header -->
    <div class="glass-card p-8">
      <div class="flex items-start justify-between mb-6">
        <div class="flex items-start gap-6">
          <div class="w-20 h-20 rounded-2xl bg-gradient-to-br from-primary-400 to-accent-400 flex items-center justify-center text-white text-3xl font-display font-bold">
            {{ customerInitial }}
          </div>
          <div>
            <h1 class="text-3xl font-display font-bold text-gray-900 mb-2">{{ customer.name }}</h1>
            <div class="flex items-center gap-4 text-gray-600">
              <div class="flex items-center gap-2">
                <User :size="16" />
                <span>{{ customer.contact }}</span>
              </div>
              <div class="flex items-center gap-2">
                <Phone :size="16" />
                <span>{{ customer.phone }}</span>
              </div>
              <div class="flex items-center gap-2">
                <Mail :size="16" />
                <span>{{ customer.email }}</span>
              </div>
            </div>
          </div>
        </div>
        <div class="flex gap-3">
          <button class="glass-card px-4 py-2 hover:shadow-lg transition-all flex items-center gap-2">
            <MessageCircle :size="18" />
            <span>发消息</span>
          </button>
          <button class="glass-card px-4 py-2 hover:shadow-lg transition-all flex items-center gap-2">
            <Edit :size="18" />
            <span>编辑</span>
          </button>
        </div>
      </div>

      <div class="grid grid-cols-4 gap-6">
        <div>
          <p class="text-sm text-gray-500 mb-1">行业</p>
          <p class="font-semibold text-gray-900">{{ customer.industry }}</p>
        </div>
        <div>
          <p class="text-sm text-gray-500 mb-1">状态</p>
          <span :class="statusClass">{{ customer.status }}</span>
        </div>
        <div>
          <p class="text-sm text-gray-500 mb-1">预估价值</p>
          <p class="text-xl font-display font-bold text-primary-600">{{ customer.value }}</p>
        </div>
        <div>
          <p class="text-sm text-gray-500 mb-1">最后联系</p>
          <p class="font-semibold text-gray-900">{{ customer.lastContact }}</p>
        </div>
      </div>
    </div>

    <!-- Tabs -->
    <div class="glass-card">
      <div class="flex border-b border-gray-200">
        <button
          v-for="tab in tabs"
          :key="tab.id"
          @click="activeTab = tab.id"
          :class="tabClass(tab.id)"
        >
          <component :is="tab.icon" :size="18" />
          <span>{{ tab.label }}</span>
        </button>
      </div>

      <!-- Tab Content -->
      <div class="p-6">
        <!-- Chat History -->
        <div v-if="activeTab === 'chat'" class="space-y-4">
          <div
            v-for="message in chatHistory"
            :key="message.id"
            class="flex gap-3"
          >
            <div class="w-8 h-8 rounded-full bg-gray-200 flex items-center justify-center flex-shrink-0">
              <User :size="16" class="text-gray-600" />
            </div>
            <div class="flex-1">
              <div class="flex items-center gap-2 mb-1">
                <span class="font-semibold text-sm text-gray-900">{{ message.sender }}</span>
                <span class="text-xs text-gray-500">{{ message.time }}</span>
              </div>
              <div class="bg-white rounded-xl p-4 shadow-sm">
                <p class="text-gray-800">{{ message.content }}</p>
              </div>
            </div>
          </div>
        </div>

        <!-- Follow-up Timeline -->
        <div v-if="activeTab === 'timeline'" class="space-y-6">
          <div
            v-for="event in timeline"
            :key="event.id"
            class="flex gap-4"
          >
            <div class="flex flex-col items-center">
              <div :class="timelineIconClass(event.type)">
                <component :is="getTimelineIcon(event.type)" :size="16" />
              </div>
              <div class="w-0.5 h-full bg-gray-200 mt-2"></div>
            </div>
            <div class="flex-1 pb-6">
              <div class="flex items-center gap-2 mb-1">
                <span class="font-semibold text-gray-900">{{ event.title }}</span>
                <span class="text-xs text-gray-500">{{ event.time }}</span>
              </div>
              <p class="text-sm text-gray-600">{{ event.description }}</p>
            </div>
          </div>
        </div>

        <!-- Related Cases -->
        <div v-if="activeTab === 'cases'" class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div
            v-for="caseItem in relatedCases"
            :key="caseItem.id"
            class="glass-card p-4 hover:shadow-lg transition-all cursor-pointer"
          >
            <h3 class="font-semibold text-gray-900 mb-2">{{ caseItem.title }}</h3>
            <p class="text-sm text-gray-600 mb-3">{{ caseItem.description }}</p>
            <div class="flex items-center justify-between">
              <span class="text-xs px-2 py-1 rounded-lg bg-primary-100 text-primary-700">
                {{ caseItem.category }}
              </span>
              <span class="text-xs text-gray-500">{{ caseItem.date }}</span>
            </div>
          </div>
        </div>

        <!-- Notes -->
        <div v-if="activeTab === 'notes'">
          <textarea
            v-model="notes"
            placeholder="添加客户备注..."
            class="w-full h-64 p-4 rounded-xl border border-gray-200 focus:border-primary-400 focus:ring-2 focus:ring-primary-100 outline-none transition-all resize-none"
          ></textarea>
          <div class="flex justify-end mt-4">
            <button class="px-6 py-2 bg-gradient-to-r from-primary-500 to-accent-500 text-white rounded-xl hover:shadow-lg transition-all">
              保存备注
            </button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import {
  ArrowLeft,
  User,
  Phone,
  Mail,
  MessageCircle,
  Edit,
  Clock,
  FileText,
  StickyNote,
  CheckCircle,
  PhoneCall,
  Video
} from 'lucide-vue-next'

const router = useRouter()
const route = useRoute()
const activeTab = ref('chat')
const notes = ref('')

const customer = ref({
  id: route.params.id,
  name: '深圳XX科技有限公司',
  contact: '张经理',
  phone: '138****8888',
  email: 'zhang@example.com',
  industry: '汽车',
  status: '跟进中',
  lastContact: '2天前',
  value: '50万'
})

const customerInitial = computed(() => customer.value.name.charAt(0))

const tabs = [
  { id: 'chat', label: '聊天记录', icon: MessageCircle },
  { id: 'timeline', label: '跟进时间线', icon: Clock },
  { id: 'cases', label: '相关案例', icon: FileText },
  { id: 'notes', label: '备注', icon: StickyNote }
]

const chatHistory = ref([
  {
    id: 1,
    sender: '张经理',
    time: '2天前 14:30',
    content: '你好，我们公司有一批汽车零部件需要做失效分析，能否提供报价？'
  },
  {
    id: 2,
    sender: '我',
    time: '2天前 15:00',
    content: '您好张经理，可以的。请问是什么类型的零部件？具体需要做哪些测试项目？'
  },
  {
    id: 3,
    sender: '张经理',
    time: '2天前 15:30',
    content: '主要是连接器和芯片，需要做AEC-Q100认证相关的测试。'
  }
])

const timeline = ref([
  {
    id: 1,
    type: 'call',
    title: '电话沟通',
    description: '讨论了AEC-Q100认证的具体要求和时间安排',
    time: '2天前'
  },
  {
    id: 2,
    type: 'quote',
    title: '发送报价单',
    description: '已发送详细报价单，包含测试项目和周期',
    time: '3天前'
  },
  {
    id: 3,
    type: 'meeting',
    title: '线上会议',
    description: '介绍了公司的检测能力和成功案例',
    time: '1周前'
  }
])

const relatedCases = ref([
  {
    id: 1,
    title: '某汽车连接器失效分析',
    description: '针对连接器引脚氧化问题进行了深入分析',
    category: '失效分析',
    date: '2024-03-15'
  },
  {
    id: 2,
    title: 'AEC-Q100认证测试',
    description: '完成了某芯片的全套AEC-Q100认证测试',
    category: 'AEC-Q100',
    date: '2024-02-20'
  }
])

const statusClass = computed(() => {
  const baseClass = 'text-sm px-3 py-1 rounded-full font-medium inline-block'
  const colorMap = {
    '潜在客户': 'bg-gray-100 text-gray-700',
    '跟进中': 'bg-primary-100 text-primary-700',
    '已成交': 'bg-green-100 text-green-700',
    '已流失': 'bg-red-100 text-red-700'
  }
  return `${baseClass} ${colorMap[customer.value.status]}`
})

const tabClass = (tabId) => {
  const baseClass = 'flex items-center gap-2 px-6 py-4 transition-all'
  if (activeTab.value === tabId) {
    return `${baseClass} border-b-2 border-primary-500 text-primary-600 font-semibold`
  }
  return `${baseClass} text-gray-600 hover:text-gray-900`
}

const timelineIconClass = (type) => {
  const baseClass = 'w-8 h-8 rounded-full flex items-center justify-center'
  const colorMap = {
    call: 'bg-blue-100 text-blue-600',
    quote: 'bg-green-100 text-green-600',
    meeting: 'bg-purple-100 text-purple-600',
    message: 'bg-orange-100 text-orange-600'
  }
  return `${baseClass} ${colorMap[type]}`
}

const getTimelineIcon = (type) => {
  const iconMap = {
    call: PhoneCall,
    quote: FileText,
    meeting: Video,
    message: MessageCircle
  }
  return iconMap[type]
}

const goBack = () => {
  router.push('/customers')
}
</script>
