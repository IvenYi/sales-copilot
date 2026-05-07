<template>
  <div class="flex items-start gap-3 p-3 rounded-xl hover:bg-white/60 transition-all duration-200 cursor-pointer group">
    <div :class="priorityDotClass"></div>
    <div class="flex-1">
      <p class="text-sm font-semibold text-gray-900 group-hover:text-primary-600 transition-colors">
        {{ followUp.customer }}
      </p>
      <p class="text-xs text-gray-600 mt-1">{{ followUp.action }}</p>
    </div>
    <div class="text-right">
      <span :class="dueDateClass">{{ followUp.dueDate }}</span>
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue'

const props = defineProps({
  followUp: Object
})

const priorityDotClass = computed(() => {
  const baseClass = 'w-2 h-2 rounded-full mt-1.5'
  const colorMap = {
    high: 'bg-accent-500',
    medium: 'bg-primary-500',
    low: 'bg-gray-400'
  }
  return `${baseClass} ${colorMap[props.followUp.priority]}`
})

const dueDateClass = computed(() => {
  const baseClass = 'text-xs font-medium px-2 py-1 rounded-lg'
  if (props.followUp.dueDate === '今天') {
    return `${baseClass} bg-accent-100 text-accent-700`
  }
  return `${baseClass} bg-gray-100 text-gray-600`
})
</script>
