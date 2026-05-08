<template>
  <div class="glass-card p-6 hover:shadow-xl transition-all duration-300 group relative">
    <!-- Action Buttons -->
    <div class="absolute top-4 right-4 flex items-center gap-2 opacity-0 group-hover:opacity-100 transition-opacity">
      <button
        @click.stop="$emit('edit', customer)"
        class="p-2 rounded-lg bg-white hover:bg-primary-50 text-primary-600 shadow-sm hover:shadow transition-all"
        title="编辑"
      >
        <Edit2 :size="16" />
      </button>
      <button
        @click.stop="$emit('delete', customer)"
        class="p-2 rounded-lg bg-white hover:bg-red-50 text-red-600 shadow-sm hover:shadow transition-all"
        title="删除"
      >
        <Trash2 :size="16" />
      </button>
    </div>

    <!-- Card Content (clickable) -->
    <div @click="$emit('click')" class="cursor-pointer">
      <div class="flex items-start justify-between mb-4 pr-20">
        <div class="flex-1">
          <h3 class="text-lg font-semibold text-gray-900 group-hover:text-primary-600 transition-colors mb-1">
            {{ customer.name }}
          </h3>
          <div class="flex items-center gap-2 text-sm text-gray-600">
            <User :size="14" />
            <span>{{ customer.contact_person || '未设置' }}</span>
            <span class="text-gray-400">·</span>
            <Phone :size="14" />
            <span>{{ customer.phone || '未设置' }}</span>
          </div>
        </div>
      </div>

      <div class="flex items-center justify-between mb-4">
        <span :class="statusClass">{{ customer.status || '潜在客户' }}</span>
        <span v-if="customer.industry" class="text-xs px-2 py-1 rounded-lg bg-secondary-100 text-secondary-700 font-medium">
          {{ customer.industry }}
        </span>
      </div>

      <div class="flex items-center justify-between pt-4 border-t border-gray-100">
        <div class="flex items-center gap-2 text-sm text-gray-500">
          <Clock :size="14" />
          <span>{{ formatDate(customer.updated_at) }}</span>
        </div>
        <div v-if="customer.email" class="text-xs text-gray-500 flex items-center gap-1">
          <Mail :size="14" />
          <span class="truncate max-w-[120px]">{{ customer.email }}</span>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue'
import { User, Phone, Clock, Mail, Edit2, Trash2 } from 'lucide-vue-next'

const props = defineProps({
  customer: {
    type: Object,
    required: true
  }
})

defineEmits(['click', 'edit', 'delete'])

const statusClass = computed(() => {
  const baseClass = 'text-xs px-3 py-1 rounded-full font-medium'
  const colorMap = {
    '潜在客户': 'bg-gray-100 text-gray-700',
    '跟进中': 'bg-primary-100 text-primary-700',
    '已成交': 'bg-green-100 text-green-700',
    '已流失': 'bg-red-100 text-red-700'
  }
  return `${baseClass} ${colorMap[props.customer.status] || colorMap['潜在客户']}`
})

const formatDate = (dateString) => {
  if (!dateString) return '未知'

  const date = new Date(dateString)
  const now = new Date()
  const diffTime = Math.abs(now - date)
  const diffDays = Math.floor(diffTime / (1000 * 60 * 60 * 24))

  if (diffDays === 0) return '今天'
  if (diffDays === 1) return '昨天'
  if (diffDays < 7) return `${diffDays}天前`
  if (diffDays < 30) return `${Math.floor(diffDays / 7)}周前`
  if (diffDays < 365) return `${Math.floor(diffDays / 30)}个月前`
  return `${Math.floor(diffDays / 365)}年前`
}
</script>
