<template>
  <div class="space-y-6 animate-fade-in">
    <!-- Loading State -->
    <div v-if="isLoading" class="glass-card p-16 text-center">
      <RefreshCw :size="48" class="mx-auto text-primary-500 animate-spin mb-4" />
      <p class="text-gray-600">加载中...</p>
    </div>

    <!-- Error State -->
    <div v-else-if="error" class="glass-card p-16 text-center">
      <AlertCircle :size="48" class="mx-auto text-red-500 mb-4" />
      <p class="text-red-600 mb-4">{{ error }}</p>
      <button @click="goBack" class="px-6 py-2 bg-gray-200 rounded-xl hover:bg-gray-300 transition-all">
        返回客户列表
      </button>
    </div>

    <!-- Customer Detail -->
    <template v-else-if="customer">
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
                <div v-if="customer.contact_person" class="flex items-center gap-2">
                  <User :size="16" />
                  <span>{{ customer.contact_person }}</span>
                </div>
                <div v-if="customer.phone" class="flex items-center gap-2">
                  <Phone :size="16" />
                  <span>{{ customer.phone }}</span>
                </div>
                <div v-if="customer.email" class="flex items-center gap-2">
                  <Mail :size="16" />
                  <span>{{ customer.email }}</span>
                </div>
              </div>
            </div>
          </div>
          <div class="flex gap-3">
            <button
              @click="showEditModal = true"
              class="glass-card px-4 py-2 hover:shadow-lg transition-all flex items-center gap-2"
            >
              <Edit :size="18" />
              <span>编辑</span>
            </button>
            <button
              @click="showAddFollowUpModal = true"
              class="px-4 py-2 bg-gradient-to-r from-primary-500 to-accent-500 text-white rounded-xl hover:shadow-lg transition-all flex items-center gap-2"
            >
              <Plus :size="18" />
              <span>添加跟进</span>
            </button>
          </div>
        </div>

        <div class="grid grid-cols-4 gap-6">
          <div>
            <p class="text-sm text-gray-500 mb-1">行业</p>
            <p class="font-semibold text-gray-900">{{ customer.industry || '未知' }}</p>
          </div>
          <div>
            <p class="text-sm text-gray-500 mb-1">状态</p>
            <span :class="statusClass">{{ customer.status || '潜在客户' }}</span>
          </div>
          <div>
            <p class="text-sm text-gray-500 mb-1">创建时间</p>
            <p class="font-semibold text-gray-900">{{ formatDate(customer.created_at) }}</p>
          </div>
          <div>
            <p class="text-sm text-gray-500 mb-1">最后更新</p>
            <p class="font-semibold text-gray-900">{{ formatDate(customer.updated_at) }}</p>
          </div>
        </div>

        <!-- Tags -->
        <div v-if="customer.tags && customer.tags.length > 0" class="flex gap-2 mt-4">
          <span
            v-for="tag in customer.tags"
            :key="tag"
            class="text-xs px-3 py-1 rounded-full bg-primary-100 text-primary-700"
          >
            {{ tag }}
          </span>
        </div>

        <!-- Notes -->
        <div v-if="customer.notes" class="mt-4 p-4 rounded-xl bg-gray-50">
          <p class="text-sm text-gray-700">{{ customer.notes }}</p>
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
            <span v-if="getTabCount(tab.id)" class="ml-2 px-2 py-0.5 rounded-full bg-primary-100 text-primary-700 text-xs font-semibold">
              {{ getTabCount(tab.id) }}
            </span>
          </button>
        </div>

        <!-- Tab Content -->
        <div class="p-6">
          <!-- Chat History -->
          <div v-if="activeTab === 'chat'">
            <div v-if="chatHistory.length === 0" class="text-center py-12">
              <MessageCircle :size="48" class="mx-auto text-gray-300 mb-4" />
              <p class="text-gray-600">暂无聊天记录</p>
              <button
                @click="showAddChatModal = true"
                class="mt-4 px-6 py-2 bg-primary-500 text-white rounded-xl hover:shadow-lg transition-all"
              >
                添加聊天记录
              </button>
            </div>
            <div v-else class="space-y-4">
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
                    <span class="text-xs text-gray-500">{{ formatDate(message.timestamp) }}</span>
                  </div>
                  <div class="bg-white rounded-xl p-4 shadow-sm">
                    <p class="text-gray-800">{{ message.content }}</p>
                  </div>
                </div>
              </div>
              <button
                @click="showAddChatModal = true"
                class="w-full py-3 border-2 border-dashed border-gray-300 rounded-xl hover:border-primary-400 hover:bg-primary-50 transition-all text-gray-600 hover:text-primary-600 font-semibold"
              >
                + 添加聊天记录
              </button>
            </div>
          </div>

          <!-- Follow-up Timeline -->
          <div v-if="activeTab === 'timeline'">
            <div v-if="followUps.length === 0" class="text-center py-12">
              <Clock :size="48" class="mx-auto text-gray-300 mb-4" />
              <p class="text-gray-600">暂无跟进记录</p>
              <button
                @click="showAddFollowUpModal = true"
                class="mt-4 px-6 py-2 bg-primary-500 text-white rounded-xl hover:shadow-lg transition-all"
              >
                添加跟进记录
              </button>
            </div>
            <div v-else class="space-y-6">
              <div
                v-for="(followUp, index) in followUps"
                :key="followUp.id"
                class="flex gap-4"
              >
                <div class="flex flex-col items-center">
                  <div class="w-8 h-8 rounded-full bg-primary-100 text-primary-600 flex items-center justify-center">
                    <Clock :size="16" />
                  </div>
                  <div v-if="index < followUps.length - 1" class="w-0.5 h-full bg-gray-200 mt-2"></div>
                </div>
                <div class="flex-1 pb-6">
                  <div class="flex items-center gap-2 mb-1">
                    <span class="font-semibold text-gray-900">{{ followUp.type || '跟进' }}</span>
                    <span class="text-xs text-gray-500">{{ formatDate(followUp.follow_up_date) }}</span>
                  </div>
                  <p class="text-sm text-gray-600">{{ followUp.notes }}</p>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- Add Chat Modal -->
      <div v-if="showAddChatModal" class="fixed inset-0 bg-black/50 backdrop-blur-sm z-50 flex items-center justify-center p-4">
        <div class="glass-card max-w-2xl w-full p-8">
          <h2 class="text-2xl font-display font-bold text-gray-900 mb-6">添加聊天记录</h2>
          <div class="space-y-4">
            <div>
              <label class="block text-sm font-semibold text-gray-700 mb-2">发送者</label>
              <input
                v-model="newChat.sender"
                type="text"
                placeholder="例如：张经理"
                class="w-full px-4 py-3 rounded-xl border border-gray-200 focus:border-primary-400 focus:ring-2 focus:ring-primary-100 outline-none transition-all"
              />
            </div>
            <div>
              <label class="block text-sm font-semibold text-gray-700 mb-2">内容</label>
              <textarea
                v-model="newChat.content"
                placeholder="输入聊天内容..."
                rows="4"
                class="w-full px-4 py-3 rounded-xl border border-gray-200 focus:border-primary-400 focus:ring-2 focus:ring-primary-100 outline-none transition-all resize-none"
              ></textarea>
            </div>
            <div class="flex gap-3 justify-end">
              <button
                @click="showAddChatModal = false"
                class="px-6 py-3 border border-gray-200 rounded-xl hover:bg-gray-50 transition-all"
              >
                取消
              </button>
              <button
                @click="addChatMessage"
                :disabled="!newChat.sender || !newChat.content"
                class="px-6 py-3 bg-gradient-to-r from-primary-500 to-accent-500 text-white rounded-xl hover:shadow-lg transition-all disabled:opacity-50"
              >
                添加
              </button>
            </div>
          </div>
        </div>
      </div>

      <!-- Add Follow-up Modal -->
      <div v-if="showAddFollowUpModal" class="fixed inset-0 bg-black/50 backdrop-blur-sm z-50 flex items-center justify-center p-4">
        <div class="glass-card max-w-2xl w-full p-8">
          <h2 class="text-2xl font-display font-bold text-gray-900 mb-6">添加跟进记录</h2>
          <div class="space-y-4">
            <div>
              <label class="block text-sm font-semibold text-gray-700 mb-2">跟进类型</label>
              <select
                v-model="newFollowUp.type"
                class="w-full px-4 py-3 rounded-xl border border-gray-200 focus:border-primary-400 focus:ring-2 focus:ring-primary-100 outline-none transition-all"
              >
                <option value="电话沟通">电话沟通</option>
                <option value="邮件联系">邮件联系</option>
                <option value="现场拜访">现场拜访</option>
                <option value="线上会议">线上会议</option>
                <option value="发送报价">发送报价</option>
                <option value="其他">其他</option>
              </select>
            </div>
            <div>
              <label class="block text-sm font-semibold text-gray-700 mb-2">跟进内容</label>
              <textarea
                v-model="newFollowUp.notes"
                placeholder="输入跟进内容..."
                rows="4"
                class="w-full px-4 py-3 rounded-xl border border-gray-200 focus:border-primary-400 focus:ring-2 focus:ring-primary-100 outline-none transition-all resize-none"
              ></textarea>
            </div>
            <div class="flex gap-3 justify-end">
              <button
                @click="showAddFollowUpModal = false"
                class="px-6 py-3 border border-gray-200 rounded-xl hover:bg-gray-50 transition-all"
              >
                取消
              </button>
              <button
                @click="addFollowUp"
                :disabled="!newFollowUp.notes"
                class="px-6 py-3 bg-gradient-to-r from-primary-500 to-accent-500 text-white rounded-xl hover:shadow-lg transition-all disabled:opacity-50"
              >
                添加
              </button>
            </div>
          </div>
        </div>
      </div>

      <!-- Edit Customer Modal -->
      <CustomerModal
        v-if="showEditModal"
        :customer="customer"
        :is-edit="true"
        @close="showEditModal = false"
        @save="handleEditCustomer"
      />

      <!-- Success Toast -->
      <Transition name="toast">
        <div
          v-if="showSuccessToast"
          class="fixed bottom-8 right-8 bg-green-500 text-white px-6 py-3 rounded-lg shadow-lg flex items-center gap-2 z-50"
        >
          <CheckCircle :size="20" />
          <span>{{ successMessage }}</span>
        </div>
      </Transition>

      <!-- Error Toast -->
      <Transition name="toast">
        <div
          v-if="showErrorToast"
          class="fixed bottom-8 right-8 bg-red-500 text-white px-6 py-3 rounded-lg shadow-lg flex items-center gap-2 z-50"
        >
          <AlertCircle :size="20" />
          <span>{{ errorMessage }}</span>
        </div>
      </Transition>
    </template>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import {
  ArrowLeft,
  User,
  Phone,
  Mail,
  MessageCircle,
  Edit,
  Clock,
  Plus,
  RefreshCw,
  AlertCircle,
  CheckCircle
} from 'lucide-vue-next'
import CustomerModal from '../components/CustomerModal.vue'

const router = useRouter()
const route = useRoute()
const activeTab = ref('chat')
const isLoading = ref(true)
const error = ref(null)

const customer = ref(null)
const chatHistory = ref([])
const followUps = ref([])

const showAddChatModal = ref(false)
const showAddFollowUpModal = ref(false)
const showEditModal = ref(false)

// Toast state
const showSuccessToast = ref(false)
const showErrorToast = ref(false)
const successMessage = ref('')
const errorMessage = ref('')

const newChat = ref({
  sender: '',
  content: ''
})

const newFollowUp = ref({
  type: '电话沟通',
  notes: ''
})

const tabs = [
  { id: 'chat', label: '聊天记录', icon: MessageCircle },
  { id: 'timeline', label: '跟进时间线', icon: Clock }
]

const customerInitial = computed(() => {
  return customer.value?.name ? customer.value.name.charAt(0) : '?'
})

const statusClass = computed(() => {
  const baseClass = 'text-sm px-3 py-1 rounded-full font-medium inline-block'
  const status = customer.value?.status || '潜在客户'
  const colorMap = {
    '潜在客户': 'bg-gray-100 text-gray-700',
    '跟进中': 'bg-primary-100 text-primary-700',
    '已成交': 'bg-green-100 text-green-700',
    '已流失': 'bg-red-100 text-red-700'
  }
  return `${baseClass} ${colorMap[status] || colorMap['潜在客户']}`
})

onMounted(async () => {
  await loadCustomerDetail()
})

const loadCustomerDetail = async () => {
  isLoading.value = true
  error.value = null

  try {
    // Load customer info
    const customerResponse = await fetch(`http://localhost:8000/api/v1/customers/${route.params.id}`)
    if (!customerResponse.ok) {
      throw new Error('客户不存在')
    }
    customer.value = await customerResponse.json()

    // Load chat history
    const chatResponse = await fetch(`http://localhost:8000/api/v1/customers/${route.params.id}/chats`)
    if (chatResponse.ok) {
      chatHistory.value = await chatResponse.json()
    }

    // Load follow-ups
    const followUpResponse = await fetch(`http://localhost:8000/api/v1/customers/${route.params.id}/follow-ups`)
    if (followUpResponse.ok) {
      followUps.value = await followUpResponse.json()
    }
  } catch (err) {
    error.value = err.message
  } finally {
    isLoading.value = false
  }
}

const addChatMessage = async () => {
  try {
    const response = await fetch(`http://localhost:8000/api/v1/customers/${route.params.id}/chats`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        sender: newChat.value.sender,
        content: newChat.value.content,
        timestamp: new Date().toISOString()
      })
    })

    if (response.ok) {
      const chat = await response.json()
      chatHistory.value.push(chat)
      showAddChatModal.value = false
      newChat.value = { sender: '', content: '' }
      showSuccess('聊天记录已添加')
    } else {
      showError('添加失败')
    }
  } catch (error) {
    showError('添加失败：无法连接到服务器')
  }
}

const addFollowUp = async () => {
  try {
    const response = await fetch(`http://localhost:8000/api/v1/customers/${route.params.id}/follow-ups`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        type: newFollowUp.value.type,
        notes: newFollowUp.value.notes,
        follow_up_date: new Date().toISOString()
      })
    })

    if (response.ok) {
      const followUp = await response.json()
      followUps.value.unshift(followUp)
      showAddFollowUpModal.value = false
      newFollowUp.value = { type: '电话沟通', notes: '' }
      showSuccess('跟进记录已添加')
    } else {
      showError('添加失败')
    }
  } catch (error) {
    showError('添加失败：无法连接到服务器')
  }
}

const handleEditCustomer = async (customerData) => {
  try {
    const response = await fetch(`http://localhost:8000/api/v1/customers/${route.params.id}`, {
      method: 'PUT',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify(customerData)
    })

    if (response.ok) {
      const updatedCustomer = await response.json()
      customer.value = updatedCustomer
      showEditModal.value = false
      showSuccess('客户信息已更新')
    } else {
      showError('更新失败')
    }
  } catch (error) {
    showError('更新失败：无法连接到服务器')
  }
}

const showSuccess = (message) => {
  successMessage.value = message
  showSuccessToast.value = true
  setTimeout(() => {
    showSuccessToast.value = false
  }, 3000)
}

const showError = (message) => {
  errorMessage.value = message
  showErrorToast.value = true
  setTimeout(() => {
    showErrorToast.value = false
  }, 3000)
}

const tabClass = (tabId) => {
  const baseClass = 'flex items-center gap-2 px-6 py-4 transition-all'
  if (activeTab.value === tabId) {
    return `${baseClass} border-b-2 border-primary-500 text-primary-600 font-semibold`
  }
  return `${baseClass} text-gray-600 hover:text-gray-900`
}

const getTabCount = (tabId) => {
  if (tabId === 'chat') return chatHistory.value.length
  if (tabId === 'timeline') return followUps.value.length
  return 0
}

const formatDate = (dateString) => {
  if (!dateString) return '未知'
  const date = new Date(dateString)
  return date.toLocaleString('zh-CN')
}

const goBack = () => {
  router.push('/customers')
}
</script>

<style scoped>
.toast-enter-active,
.toast-leave-active {
  transition: all 0.3s ease;
}

.toast-enter-from {
  transform: translateX(100%);
  opacity: 0;
}

.toast-leave-to {
  transform: translateX(100%);
  opacity: 0;
}
</style>
