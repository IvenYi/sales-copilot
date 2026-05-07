<template>
  <div class="glass-card p-4 hover:shadow-lg transition-all duration-300 cursor-pointer group">
    <div class="flex items-start justify-between mb-3">
      <div class="flex items-center gap-2">
        <span :class="sourceClass">{{ lead.source }}</span>
        <span :class="priorityClass">{{ priorityText }}</span>
      </div>
      <span class="text-xs text-gray-500">{{ lead.time }}</span>
    </div>

    <h3 class="text-base font-semibold text-gray-900 mb-2 group-hover:text-primary-600 transition-colors">
      {{ lead.title }}
    </h3>

    <div class="flex items-center justify-between">
      <div class="flex items-center gap-2">
        <User :size="14" class="text-gray-400" />
        <span class="text-sm text-gray-600">{{ lead.user }}</span>
      </div>
      <div class="flex gap-2">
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
</template>

<script setup>
import { computed } from 'vue'
import { User } from 'lucide-vue-next'

const props = defineProps({
  lead: Object
})

const sourceClass = computed(() => {
  const baseClass = 'text-xs px-2 py-1 rounded-lg font-medium'
  const colorMap = {
    '知乎': 'bg-blue-100 text-blue-700',
    '小红书': 'bg-red-100 text-red-700',
    '招投标': 'bg-green-100 text-green-700',
    'B站': 'bg-pink-100 text-pink-700'
  }
  return `${baseClass} ${colorMap[props.lead.source] || 'bg-gray-100 text-gray-700'}`
})

const priorityClass = computed(() => {
  const baseClass = 'text-xs px-2 py-1 rounded-lg font-medium'
  const colorMap = {
    high: 'bg-accent-100 text-accent-700',
    medium: 'bg-primary-100 text-primary-700',
    low: 'bg-gray-100 text-gray-700'
  }
  return `${baseClass} ${colorMap[props.lead.priority]}`
})

const priorityText = computed(() => {
  const textMap = {
    high: '高优先级',
    medium: '中优先级',
    low: '低优先级'
  }
  return textMap[props.lead.priority]
})
</script>
