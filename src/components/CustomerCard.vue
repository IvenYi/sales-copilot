<template>
  <div class="glass-card p-6 hover:shadow-xl transition-all duration-300 cursor-pointer group">
    <div class="flex items-start justify-between mb-4">
      <div class="flex-1">
        <h3 class="text-lg font-semibold text-gray-900 group-hover:text-primary-600 transition-colors mb-1">
          {{ customer.name }}
        </h3>
        <div class="flex items-center gap-2 text-sm text-gray-600">
          <User :size="14" />
          <span>{{ customer.contact }}</span>
          <span class="text-gray-400">·</span>
          <Phone :size="14" />
          <span>{{ customer.phone }}</span>
        </div>
      </div>
      <span :class="statusClass">{{ customer.status }}</span>
    </div>

    <div class="flex items-center gap-2 mb-4">
      <span class="text-xs px-2 py-1 rounded-lg bg-secondary-100 text-secondary-700 font-medium">
        {{ customer.industry }}
      </span>
      <span
        v-for="tag in customer.tags"
        :key="tag"
        class="text-xs px-2 py-1 rounded-lg bg-gray-100 text-gray-600"
      >
        {{ tag }}
      </span>
    </div>

    <div class="flex items-center justify-between pt-4 border-t border-gray-100">
      <div class="flex items-center gap-2 text-sm text-gray-500">
        <Clock :size="14" />
        <span>{{ customer.lastContact }}</span>
      </div>
      <div class="text-right">
        <p class="text-xs text-gray-500">预估价值</p>
        <p class="text-lg font-display font-bold text-primary-600">{{ customer.value }}</p>
      </div>
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue'
import { User, Phone, Clock } from 'lucide-vue-next'

const props = defineProps({
  customer: Object
})

const statusClass = computed(() => {
  const baseClass = 'text-xs px-3 py-1 rounded-full font-medium'
  const colorMap = {
    '潜在客户': 'bg-gray-100 text-gray-700',
    '跟进中': 'bg-primary-100 text-primary-700',
    '已成交': 'bg-green-100 text-green-700',
    '已流失': 'bg-red-100 text-red-700'
  }
  return `${baseClass} ${colorMap[props.customer.status]}`
})
</script>
