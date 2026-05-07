<template>
  <div class="space-y-6 animate-fade-in">
    <!-- Header -->
    <div class="flex items-center justify-between">
      <div>
        <h1 class="text-4xl font-display font-bold text-gray-900 mb-2">客户列表</h1>
        <p class="text-gray-600">管理您的所有客户信息</p>
      </div>
      <button class="glass-card px-6 py-3 hover:shadow-xl transition-all duration-300 flex items-center gap-2 group">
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
            type="text"
            placeholder="搜索客户名称、联系人..."
            class="w-full pl-12 pr-4 py-3 rounded-xl border border-gray-200 focus:border-primary-400 focus:ring-2 focus:ring-primary-100 outline-none transition-all"
          />
        </div>
        <div class="flex gap-3">
          <select
            v-model="filterIndustry"
            class="px-4 py-3 rounded-xl border border-gray-200 focus:border-primary-400 focus:ring-2 focus:ring-primary-100 outline-none transition-all"
          >
            <option value="">所有行业</option>
            <option value="汽车">汽车</option>
            <option value="电子">电子</option>
            <option value="医疗">医疗</option>
          </select>
          <select
            v-model="filterStatus"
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

    <!-- Customer Grid -->
    <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
      <CustomerCard
        v-for="customer in filteredCustomers"
        :key="customer.id"
        :customer="customer"
        @click="goToCustomer(customer.id)"
      />
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { useRouter } from 'vue-router'
import { Plus, Search } from 'lucide-vue-next'
import CustomerCard from '../components/CustomerCard.vue'

const router = useRouter()
const searchQuery = ref('')
const filterIndustry = ref('')
const filterStatus = ref('')

const customers = ref([
  {
    id: 1,
    name: '深圳XX科技有限公司',
    contact: '张经理',
    phone: '138****8888',
    industry: '汽车',
    status: '跟进中',
    lastContact: '2天前',
    value: '50万',
    tags: ['AEC-Q100', '失效分析']
  },
  {
    id: 2,
    name: '上海YY电子股份',
    contact: '李总',
    phone: '139****9999',
    industry: '电子',
    status: '已成交',
    lastContact: '1周前',
    value: '120万',
    tags: ['可靠性测试', '芯片']
  },
  {
    id: 3,
    name: '北京ZZ汽车集团',
    contact: '王工',
    phone: '136****6666',
    industry: '汽车',
    status: '潜在客户',
    lastContact: '3天前',
    value: '80万',
    tags: ['零部件检测']
  },
  {
    id: 4,
    name: '广州AA新能源',
    contact: '刘经理',
    phone: '137****7777',
    industry: '汽车',
    status: '跟进中',
    lastContact: '1天前',
    value: '200万',
    tags: ['电池测试', '失效分析']
  },
  {
    id: 5,
    name: '杭州BB半导体',
    contact: '陈总',
    phone: '135****5555',
    industry: '电子',
    status: '已成交',
    lastContact: '5天前',
    value: '90万',
    tags: ['芯片测试']
  },
  {
    id: 6,
    name: '苏州CC医疗器械',
    contact: '赵经理',
    phone: '134****4444',
    industry: '医疗',
    status: '潜在客户',
    lastContact: '1周前',
    value: '60万',
    tags: ['医疗器械检测']
  }
])

const filteredCustomers = computed(() => {
  return customers.value.filter(customer => {
    const matchSearch = !searchQuery.value ||
      customer.name.includes(searchQuery.value) ||
      customer.contact.includes(searchQuery.value)

    const matchIndustry = !filterIndustry.value || customer.industry === filterIndustry.value
    const matchStatus = !filterStatus.value || customer.status === filterStatus.value

    return matchSearch && matchIndustry && matchStatus
  })
})

const goToCustomer = (id) => {
  router.push(`/customers/${id}`)
}
</script>
