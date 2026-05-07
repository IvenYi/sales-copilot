<template>
  <div class="glass-card p-6 hover:shadow-xl transition-all duration-300 group cursor-pointer">
    <div class="flex items-start justify-between mb-4">
      <div class="flex items-center gap-3">
        <div :class="iconClass">
          <component :is="icon" :size="24" />
        </div>
        <div>
          <p class="text-sm text-gray-500 font-medium">{{ label }}</p>
          <p class="text-3xl font-display font-bold text-gray-900 mt-1">{{ value }}</p>
        </div>
      </div>
    </div>
    <div class="flex items-center gap-2">
      <span :class="changeClass">
        {{ change }}
      </span>
      <span class="text-sm text-gray-500">vs 上月</span>
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue'

const props = defineProps({
  label: String,
  value: String,
  change: String,
  icon: Object,
  color: String
})

const iconClass = computed(() => {
  const baseClass = 'w-12 h-12 rounded-xl flex items-center justify-center group-hover:scale-110 transition-transform duration-300'
  const colorMap = {
    primary: 'bg-primary-100 text-primary-600',
    secondary: 'bg-secondary-100 text-secondary-600',
    accent: 'bg-accent-100 text-accent-600'
  }
  return `${baseClass} ${colorMap[props.color] || colorMap.primary}`
})

const changeClass = computed(() => {
  const isPositive = props.change.startsWith('+')
  return `text-sm font-semibold ${isPositive ? 'text-green-600' : 'text-gray-600'}`
})
</script>
