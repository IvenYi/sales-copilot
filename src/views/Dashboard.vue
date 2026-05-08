<template>
  <div class="space-y-6 animate-fade-in">
    <!-- Header -->
    <div class="flex items-center justify-between">
      <div>
        <h1 class="text-4xl font-display font-bold text-gray-900 mb-2">
          {{ greeting }}，{{ userName }} 👋
        </h1>
        <p class="text-gray-600">今天是 {{ currentDate }}，让我们开始新的一天</p>
      </div>
      <button
        @click="createNewCustomer"
        class="glass-card px-6 py-3 hover:shadow-xl transition-all duration-300 flex items-center gap-2 group"
      >
        <Plus :size="20" class="group-hover:rotate-90 transition-transform duration-300" />
        <span class="font-semibold">新建客户</span>
      </button>
    </div>

    <!-- Stats Cards -->
    <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
      <StatCard
        v-for="stat in stats"
        :key="stat.label"
        :label="stat.label"
        :value="stat.value"
        :change="stat.change"
        :icon="stat.icon"
        :color="stat.color"
        :loading="isLoadingStats"
      />
    </div>

    <!-- Main Content Grid -->
    <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
      <!-- Today's Leads -->
      <div class="lg:col-span-2 glass-card p-6">
        <div class="flex items-center justify-between mb-6">
          <h2 class="text-2xl font-display font-semibold text-gray-900">今日线索</h2>
          <router-link to="/leads" class="text-primary-600 hover:text-primary-700 font-semibold text-sm flex items-center gap-1">
            查看全部
            <ArrowRight :size="16" />
          </router-link>
        </div>

        <div v-if="isLoadingLeads" class="space-y-4">
          <div v-for="i in 3" :key="i" class="animate-pulse">
            <div class="h-24 bg-gray-200 rounded-xl"></div>
          </div>
        </div>

        <div v-else-if="todayLeads.length > 0" class="space-y-4">
          <LeadCard
            v-for="lead in todayLeads"
            :key="lead.id"
            :lead="lead"
          />
        </div>

        <div v-else class="text-center py-12">
          <Sparkles :size="48" class="mx-auto text-gray-300 mb-3" />
          <p class="text-gray-500">今天还没有新线索</p>
        </div>
      </div>

      <!-- Follow-up Reminders -->
      <div class="glass-card p-6">
        <div class="flex items-center justify-between mb-6">
          <h2 class="text-2xl font-display font-semibold text-gray-900">待跟进</h2>
          <Bell :size="20" class="text-accent-500" />
        </div>

        <div v-if="isLoadingFollowUps" class="space-y-3">
          <div v-for="i in 3" :key="i" class="animate-pulse">
            <div class="h-20 bg-gray-200 rounded-xl"></div>
          </div>
        </div>

        <div v-else-if="followUps.length > 0" class="space-y-3">
          <FollowUpCard
            v-for="followUp in followUps"
            :key="followUp.id"
            :followUp="followUp"
          />
        </div>

        <div v-else class="text-center py-12">
          <CheckCircle :size="48" class="mx-auto text-gray-300 mb-3" />
          <p class="text-gray-500">暂无待跟进事项</p>
        </div>
      </div>
    </div>

    <!-- Recent Customers -->
    <div class="glass-card p-6">
      <div class="flex items-center justify-between mb-6">
        <h2 class="text-2xl font-display font-semibold text-gray-900">最近客户</h2>
        <router-link to="/customers" class="text-primary-600 hover:text-primary-700 font-semibold text-sm flex items-center gap-1">
          查看全部
          <ArrowRight :size="16" />
        </router-link>
      </div>

      <div v-if="isLoadingCustomers" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
        <div v-for="i in 6" :key="i" class="animate-pulse">
          <div class="h-32 bg-gray-200 rounded-xl"></div>
        </div>
      </div>

      <div v-else-if="recentCustomers.length > 0" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
        <CustomerCard
          v-for="customer in recentCustomers"
          :key="customer.id"
          :customer="customer"
          @click="viewCustomer(customer.id)"
        />
      </div>

      <div v-else class="text-center py-12">
        <Users :size="48" class="mx-auto text-gray-300 mb-3" />
        <p class="text-gray-500">还没有客户数据</p>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import {
  Plus,
  ArrowRight,
  Bell,
  TrendingUp,
  Users,
  Target,
  Sparkles,
  CheckCircle
} from 'lucide-vue-next'
import StatCard from '../components/StatCard.vue'
import LeadCard from '../components/LeadCard.vue'
import FollowUpCard from '../components/FollowUpCard.vue'
import CustomerCard from '../components/CustomerCard.vue'

const router = useRouter()

const userName = '销售顾问'
const isLoadingStats = ref(true)
const isLoadingLeads = ref(true)
const isLoadingFollowUps = ref(true)
const isLoadingCustomers = ref(true)

const greeting = computed(() => {
  const hour = new Date().getHours()
  if (hour < 12) return '早上好'
  if (hour < 18) return '下午好'
  return '晚上好'
})

const currentDate = computed(() => {
  const date = new Date()
  return date.toLocaleDateString('zh-CN', {
    year: 'numeric',
    month: 'long',
    day: 'numeric',
    weekday: 'long'
  })
})

const stats = ref([
  {
    label: '总客户数',
    value: '0',
    change: '+0%',
    icon: Users,
    color: 'primary'
  },
  {
    label: '本月新增',
    value: '0',
    change: '+0%',
    icon: TrendingUp,
    color: 'secondary'
  },
  {
    label: '待跟进',
    value: '0',
    change: '0',
    icon: Target,
    color: 'accent'
  },
  {
    label: '今日线索',
    value: '0',
    change: '+0',
    icon: Sparkles,
    color: 'primary'
  }
])

const todayLeads = ref([])
const followUps = ref([])
const recentCustomers = ref([])

onMounted(async () => {
  await Promise.all([
    loadStats(),
    loadTodayLeads(),
    loadFollowUps(),
    loadRecentCustomers()
  ])
})

const loadStats = async () => {
  isLoadingStats.value = true
  try {
    const customersResponse = await fetch('http://localhost:8000/api/v1/customers')
    if (customersResponse.ok) {
      const customers = await customersResponse.json()
      stats.value[0].value = customers.length.toString()

      const thisMonth = new Date().getMonth()
      const thisYear = new Date().getFullYear()
      const thisMonthCustomers = customers.filter(c => {
        const createdDate = new Date(c.created_at)
        return createdDate.getMonth() === thisMonth && createdDate.getFullYear() === thisYear
      })
      stats.value[1].value = thisMonthCustomers.length.toString()

      const followingCustomers = customers.filter(c => c.status === '跟进中')
      stats.value[2].value = followingCustomers.length.toString()
    }

    const leadsResponse = await fetch('http://localhost:8000/api/v1/leads')
    if (leadsResponse.ok) {
      const leads = await leadsResponse.json()
      const today = new Date().toDateString()
      const todayLeadsCount = leads.filter(l => {
        const leadDate = new Date(l.created_at).toDateString()
        return leadDate === today
      })
      stats.value[3].value = todayLeadsCount.length.toString()
    }
  } catch (error) {
    console.error('Failed to load stats:', error)
  } finally {
    isLoadingStats.value = false
  }
}

const loadTodayLeads = async () => {
  isLoadingLeads.value = true
  try {
    const response = await fetch('http://localhost:8000/api/v1/leads')
    if (response.ok) {
      const leads = await response.json()
      const today = new Date().toDateString()
      todayLeads.value = leads
        .filter(l => new Date(l.created_at).toDateString() === today)
        .slice(0, 5)
    }
  } catch (error) {
    console.error('Failed to load today leads:', error)
  } finally {
    isLoadingLeads.value = false
  }
}

const loadFollowUps = async () => {
  isLoadingFollowUps.value = true
  try {
    const response = await fetch('http://localhost:8000/api/v1/customers')
    if (response.ok) {
      const customers = await response.json()
      followUps.value = customers
        .filter(c => c.status === '跟进中')
        .slice(0, 5)
        .map(c => ({
          id: c.id,
          customer: c.name,
          action: '跟进客户',
          dueDate: '待定',
          priority: 'medium'
        }))
    }
  } catch (error) {
    console.error('Failed to load follow-ups:', error)
  } finally {
    isLoadingFollowUps.value = false
  }
}

const loadRecentCustomers = async () => {
  isLoadingCustomers.value = true
  try {
    const response = await fetch('http://localhost:8000/api/v1/customers')
    if (response.ok) {
      const customers = await response.json()
      recentCustomers.value = customers
        .sort((a, b) => new Date(b.created_at) - new Date(a.created_at))
        .slice(0, 6)
    }
  } catch (error) {
    console.error('Failed to load recent customers:', error)
  } finally {
    isLoadingCustomers.value = false
  }
}

const createNewCustomer = () => {
  router.push('/customers?action=create')
}

const viewCustomer = (customerId) => {
  router.push(`/customers/${customerId}`)
}
</script>
