<template>
  <div class="flex items-start gap-4 p-4 rounded-xl hover:bg-white/40 transition-all duration-200">
    <div :class="iconClass">
      <component :is="activityIcon" :size="16" />
    </div>
    <div class="flex-1">
      <p class="text-sm text-gray-900">{{ activity.content }}</p>
      <p class="text-xs text-gray-500 mt-1">{{ activity.time }}</p>
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue'
import { MessageCircle, FileText, Video, Phone } from 'lucide-vue-next'

const props = defineProps({
  activity: Object
})

const activityIcon = computed(() => {
  const iconMap = {
    message: MessageCircle,
    quote: FileText,
    meeting: Video,
    call: Phone
  }
  return iconMap[props.activity.type] || MessageCircle
})

const iconClass = computed(() => {
  const baseClass = 'w-8 h-8 rounded-lg flex items-center justify-center'
  const colorMap = {
    message: 'bg-blue-100 text-blue-600',
    quote: 'bg-green-100 text-green-600',
    meeting: 'bg-purple-100 text-purple-600',
    call: 'bg-orange-100 text-orange-600'
  }
  return `${baseClass} ${colorMap[props.activity.type] || 'bg-gray-100 text-gray-600'}`
})
</script>
