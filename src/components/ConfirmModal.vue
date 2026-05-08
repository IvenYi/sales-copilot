<template>
  <div class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50 p-4">
    <div class="bg-white rounded-2xl shadow-2xl max-w-md w-full animate-scale-in">
      <!-- Header -->
      <div class="px-6 py-4 border-b border-gray-200">
        <h2 class="text-xl font-bold text-gray-900 flex items-center gap-2">
          <AlertTriangle :size="24" class="text-red-500" />
          {{ title }}
        </h2>
      </div>

      <!-- Content -->
      <div class="px-6 py-6">
        <p class="text-gray-600">{{ message }}</p>
      </div>

      <!-- Actions -->
      <div class="px-6 py-4 bg-gray-50 rounded-b-2xl flex items-center justify-end gap-3">
        <button
          @click="$emit('cancel')"
          class="px-6 py-2.5 rounded-xl border border-gray-200 hover:bg-white transition-all font-semibold"
        >
          取消
        </button>
        <button
          @click="$emit('confirm')"
          class="px-6 py-2.5 rounded-xl bg-red-500 text-white hover:bg-red-600 transition-all font-semibold"
        >
          确认删除
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { AlertTriangle } from 'lucide-vue-next'

defineProps({
  title: {
    type: String,
    default: '确认操作'
  },
  message: {
    type: String,
    required: true
  }
})

defineEmits(['confirm', 'cancel'])
</script>

<style scoped>
@keyframes scale-in {
  from {
    opacity: 0;
    transform: scale(0.95);
  }
  to {
    opacity: 1;
    transform: scale(1);
  }
}

.animate-scale-in {
  animation: scale-in 0.2s ease-out;
}
</style>
