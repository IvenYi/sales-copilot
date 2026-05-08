<template>
  <div class="space-y-6 animate-fade-in">
    <!-- Header -->
    <div class="flex items-center justify-between">
      <div>
        <h1 class="text-4xl font-display font-bold text-gray-900 mb-2">客户列表</h1>
        <p class="text-gray-600">管理您的所有客户信息</p>
      </div>
      <button
        @click="showAddModal = true"
        class="glass-card px-6 py-3 hover:shadow-xl transition-all duration-300 flex items-center gap-2 group"
      >
        <Plus :size="20" class="group-hover:rotate-90 transition-transform duration-300" />
        <span class="font-semibold">新建客户</span>
      </button>
    </div>

    <!-- Search and Filters -->
    <div class="glass-card p-6">
      <div class="flex flex-col md:flex-row gap-4">
        <div class="flex-1 relative">
          <Search :size="20" class="absolute left-4 top-1/2 transform -translate-y-1/2 text-gray-400" />
          <input
            v-model="searchQuery"
            @input="debouncedSearch"
            type="text"
            placeholder="搜索客户名称、联系人..."
            class="w-full pl-12 pr-4 py-3 rounded-xl border border-gray-200 focus:border-primary-400 focus:ring-2 focus:ring-primary-100 outline-none transition-all"
          />
        </div>
        <div class="flex gap-3">
          <select
            v-model="filterIndustry"
            @change="loadCustomers"
            class="px-4 py-3 rounded-xl border border-gray-200 focus:border-primary-400 focus:ring-2 focus:ring-primary-100 outline-none transition-all"
          >
            <option value="">所有行业</option>
            <option value="汽车">汽车</option>
            <option value="电子">电子</option>
            <option value="医疗">医疗</option>
            <option value="制造">制造</option>
            <option value="其他">其他</option>
          </select>
          <select
            v-model="filterStatus"
            @change="loadCustomers"
            class="px-4 py-3 rounded-xl border border-gray-200 focus:border-primary-400 focus:ring-2 focus:ring-primary-100 outline-none transition-all"
          >
            <option value="">所有状态</option>
            <option value="潜在客户">潜在客户</option>
            <option value="跟进中">跟进中</option>
            <option value="已成交">已成交</option>
            <option value="已流失">已流失</option>
          </select>
        </div>
      </div>
    </div>

    <!-- Loading State -->
    <div v-if="loading" class="flex justify-center items-center py-20">
      <div class="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-500"></div>
    </div>

    <!-- Empty State -->
    <div v-else-if="customers.length === 0" class="glass-card p-12 text-center">
      <div class="text-gray-400 mb-4">
        <Users :size="64" class="mx-auto mb-4" />
        <p class="text-xl font-semibold text-gray-600">还没有客户</p>
        <p class="text-gray-500 mt-2">点击"新建客户"按钮添加第一个客户</p>
      </div>
    </div>

    <!-- Customer Grid -->
    <div v-else class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
      <CustomerCard
        v-for="customer in customers"
        :key="customer.id"
        :customer="customer"
        @click="goToCustomer(customer.id)"
        @edit="editCustomer(customer)"
        @delete="confirmDelete(customer)"
      />
    </div>

    <!-- Pagination -->
    <div v-if="totalPages > 1" class="flex justify-center items-center gap-2">
      <button
        @click="changePage(currentPage - 1)"
        :disabled="currentPage === 1"
        class="px-4 py-2 rounded-lg border border-gray-200 hover:bg-gray-50 disabled:opacity-50 disabled:cursor-not-allowed"
      >
        上一页
      </button>
      <span class="px-4 py-2 text-gray-600">
        第 {{ currentPage }} / {{ totalPages }} 页
      </span>
      <button
        @click="changePage(currentPage + 1)"
        :disabled="currentPage === totalPages"
        class="px-4 py-2 rounded-lg border border-gray-200 hover:bg-gray-50 disabled:opacity-50 disabled:cursor-not-allowed"
      >
        下一页
      </button>
    </div>

    <!-- Add/Edit Customer Modal -->
    <CustomerModal
      v-if="showAddModal || showEditModal"
      :customer="editingCustomer"
      :is-edit="showEditModal"
      @close="closeModal"
      @save="handleSave"
    />

    <!-- Delete Confirmation Modal -->
    <ConfirmModal
      v-if="showDeleteModal"
      title="确认删除"
      :message="`确定要删除客户「${deletingCustomer?.name}」吗？此操作无法撤销。`"
      @confirm="handleDelete"
      @cancel="showDeleteModal = false"
    />

    <!-- Success Toast -->
    <Transition name="toast">
      <div
        v-if="showSuccessToast"
        class="fixed bottom-8 right-8 bg-green-500 text-white px-6 py-3 rounded-lg shadow-lg flex items-center gap-2"
      >
        <CheckCircle :size="20" />
        <span>{{ successMessage }}</span>
      </div>
    </Transition>

    <!-- Error Toast -->
    <Transition name="toast">
      <div
        v-if="showErrorToast"
        class="fixed bottom-8 right-8 bg-red-500 text-white px-6 py-3 rounded-lg shadow-lg flex items-center gap-2"
      >
        <AlertCircle :size="20" />
        <span>{{ errorMessage }}</span>
      </div>
    </Transition>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { Plus, Search, Users, CheckCircle, AlertCircle } from 'lucide-vue-next'
import CustomerCard from '../components/CustomerCard.vue'
import CustomerModal from '../components/CustomerModal.vue'
import ConfirmModal from '../components/ConfirmModal.vue'

const router = useRouter()

// State
const customers = ref([])
const loading = ref(false)
const searchQuery = ref('')
const filterIndustry = ref('')
const filterStatus = ref('')
const currentPage = ref(1)
const totalPages = ref(1)
const totalCustomers = ref(0)

// Modal state
const showAddModal = ref(false)
const showEditModal = ref(false)
const showDeleteModal = ref(false)
const editingCustomer = ref(null)
const deletingCustomer = ref(null)

// Toast state
const showSuccessToast = ref(false)
const showErrorToast = ref(false)
const successMessage = ref('')
const errorMessage = ref('')

// API base URL
const API_BASE = 'http://localhost:8000/api/v1'

// Load customers from API
const loadCustomers = async () => {
  loading.value = true
  try {
    const params = new URLSearchParams({
      page: currentPage.value.toString(),
      page_size: '20'
    })

    if (searchQuery.value) {
      params.append('search', searchQuery.value)
    }
    if (filterIndustry.value) {
      params.append('industry', filterIndustry.value)
    }
    if (filterStatus.value) {
      params.append('status', filterStatus.value)
    }

    const response = await fetch(`${API_BASE}/customers?${params}`)
    if (response.ok) {
      const data = await response.json()
      customers.value = data.items || []
      totalCustomers.value = data.total || 0
      totalPages.value = Math.ceil(totalCustomers.value / 20)
    } else {
      showError('加载客户列表失败')
    }
  } catch (error) {
    console.error('Failed to load customers:', error)
    showError('网络错误，请检查后端服务')
  } finally {
    loading.value = false
  }
}

// Debounced search
let searchTimeout = null
const debouncedSearch = () => {
  clearTimeout(searchTimeout)
  searchTimeout = setTimeout(() => {
    currentPage.value = 1
    loadCustomers()
  }, 500)
}

// Change page
const changePage = (page) => {
  if (page >= 1 && page <= totalPages.value) {
    currentPage.value = page
    loadCustomers()
  }
}

// Navigate to customer detail
const goToCustomer = (id) => {
  router.push(`/customers/${id}`)
}

// Edit customer
const editCustomer = (customer) => {
  editingCustomer.value = { ...customer }
  showEditModal.value = true
}

// Confirm delete
const confirmDelete = (customer) => {
  deletingCustomer.value = customer
  showDeleteModal.value = true
}

// Handle save (create or update)
const handleSave = async (customerData) => {
  try {
    if (showEditModal.value) {
      // Update existing customer
      const response = await fetch(`${API_BASE}/customers/${editingCustomer.value.id}`, {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(customerData)
      })

      if (response.ok) {
        showSuccess('客户信息已更新')
        closeModal()
        loadCustomers()
      } else {
        showError('更新客户失败')
      }
    } else {
      // Create new customer
      const response = await fetch(`${API_BASE}/customers`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(customerData)
      })

      if (response.ok) {
        showSuccess('客户已添加')
        closeModal()
        loadCustomers()
      } else {
        showError('添加客户失败')
      }
    }
  } catch (error) {
    console.error('Failed to save customer:', error)
    showError('网络错误')
  }
}

// Handle delete
const handleDelete = async () => {
  try {
    const response = await fetch(`${API_BASE}/customers/${deletingCustomer.value.id}`, {
      method: 'DELETE'
    })

    if (response.ok || response.status === 204) {
      showSuccess('客户已删除')
      showDeleteModal.value = false
      deletingCustomer.value = null
      loadCustomers()
    } else {
      showError('删除客户失败')
    }
  } catch (error) {
    console.error('Failed to delete customer:', error)
    showError('网络错误')
  }
}

// Close modal
const closeModal = () => {
  showAddModal.value = false
  showEditModal.value = false
  editingCustomer.value = null
}

// Show success toast
const showSuccess = (message) => {
  successMessage.value = message
  showSuccessToast.value = true
  setTimeout(() => {
    showSuccessToast.value = false
  }, 3000)
}

// Show error toast
const showError = (message) => {
  errorMessage.value = message
  showErrorToast.value = true
  setTimeout(() => {
    showErrorToast.value = false
  }, 3000)
}

// Load customers on mount
onMounted(() => {
  loadCustomers()
})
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
