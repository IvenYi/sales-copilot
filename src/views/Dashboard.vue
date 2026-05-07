<template>
  <div class="space-y-6 animate-fade-in">
    <!-- Header -->
    <div class="flex items-center justify-between">
      <div>
        <h1 class="text-4xl font-display font-bold text-gray-900 mb-2">
          早上好，{{ userName }} 👋
        </h1>
        <p class="text-gray-600">今天是 {{ currentDate }}，让我们开始新的一天</p>
      </div>
      <button class="glass-card px-6 py-3 hover:shadow-xl transition-all duration-300 flex items-center gap-2 group">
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
        <div class="space-y-4">
          <LeadCard
            v-for="lead in todayLeads"
            :key="lead.id"
            :lead="lead"
          />
        </div>
      </div>

      <!-- Follow-up Reminders -->
      <div class="glass-card p-6">
        <div class="flex items-center justify-between mb-6">
          <h2 class="text-2xl font-display font-semibold text-gray-900">待跟进</h2>
          <Bell :size="20" class="text-accent-500" />
        </div>
        <div class="space-y-3">
          <FollowUpCard
            v-for="followUp in followUps"
            :key="followUp.id"
            :followUp="followUp"
          />
        </div>
      </div>
    </div>

    <!-- Recent Activity -->
    <div class="glass-card p-6">
      <h2 class="text-2xl font-display font-semibold text-gray-900 mb-6">最近活动</h2>
      <div class="space-y-4">
        <ActivityItem
          v-for="activity in recentActivities"
          :key="activity.id"
          :activity="activity"
        />
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { Plus, ArrowRight, Bell, TrendingUp, Users, Target, Sparkles } from 'lucide-vue-next'
import StatCard from '../components/StatCard.vue'
import LeadCard from '../components/LeadCard.vue'
import FollowUpCard from '../components/FollowUpCard.vue'
import ActivityItem from '../components/ActivityItem.vue'

const userName = '销售顾问'
const currentDate = computed(() => {
  const date = new Date()
  return date.toLocaleDateString('zh-CN', {
    year: 'numeric',
    month: 'long',
    day: 'numeric',
    weekday: 'long'
  })
})

const stats = [
  {
    label: '总客户数',
    value: '128',
    change: '+12%',
    icon: Users,
    color: 'primary'
  },
  {
    label: '本月新增',
    value: '24',
    change: '+8%',
    icon: TrendingUp,
    color: 'secondary'
  },
  {
    label: '待跟进',
    value: '15',
    change: '-3',
    icon: Target,
    color: 'accent'
  },
  {
    label: '今日线索',
    value: '8',
    change: '+5',
    icon: Sparkles,
    color: 'primary'
  }
]

const todayLeads = ref([
  {
    id: 1,
    source: '知乎',
    title: '某芯片引脚发黑是怎么回事？',
    user: '张工',
    time: '2小时前',
    tags: ['失效分析', '芯片'],
    priority: 'high'
  },
  {
    id: 2,
    source: '招投标',
    title: '某汽车主机厂零部件可靠性测试服务采购',
    user: '采购部',
    time: '5小时前',
    tags: ['招投标', '汽车'],
    priority: 'high'
  },
  {
    id: 3,
    source: '小红书',
    title: '推荐靠谱的AEC-Q100检测机构',
    user: '李经理',
    time: '8小时前',
    tags: ['AEC-Q100', '认证'],
    priority: 'medium'
  }
])

const followUps = ref([
  {
    id: 1,
    customer: '深圳XX科技',
    action: '发送报价单',
    dueDate: '今天',
    priority: 'high'
  },
  {
    id: 2,
    customer: '上海YY电子',
    action: '电话回访',
    dueDate: '明天',
    priority: 'medium'
  },
  {
    id: 3,
    customer: '北京ZZ汽车',
    action: '提交技术方案',
    dueDate: '本周五',
    priority: 'medium'
  }
])

const recentActivities = ref([
  {
    id: 1,
    type: 'message',
    content: '收到来自"深圳XX科技"的微信消息',
    time: '10分钟前'
  },
  {
    id: 2,
    type: 'quote',
    content: '为"上海YY电子"创建了新报价单',
    time: '1小时前'
  },
  {
    id: 3,
    type: 'meeting',
    content: '完成与"北京ZZ汽车"的线上会议',
    time: '3小时前'
  }
])
</script>
