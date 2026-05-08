<template>
  <div class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50 p-4">
    <div class="bg-white rounded-2xl shadow-2xl max-w-2xl w-full max-h-[90vh] overflow-y-auto animate-scale-in">
      <!-- Header -->
      <div class="sticky top-0 bg-white border-b border-gray-200 px-6 py-4 flex items-center justify-between">
        <h2 class="text-2xl font-bold text-gray-900">
          {{ isEdit ? '编辑客户' : '新建客户' }}
        </h2>
        <button
          @click="$emit('close')"
          class="text-gray-400 hover:text-gray-600 transition-colors"
        >
          <X :size="24" />
        </button>
      </div>

      <!-- Form -->
      <form @submit.prevent="handleSubmit" class="p-6 space-y-6">
        <!-- 基本信息 -->
        <div class="space-y-4">
          <h3 class="text-lg font-semibold text-gray-900 flex items-center gap-2">
            <Building2 :size="20" class="text-primary-500" />
            基本信息
          </h3>

          <div>
            <label class="block text-sm font-medium text-gray-700 mb-2">
              公司名称 <span class="text-red-500">*</span>
            </label>
            <input
              v-model="form.name"
              type="text"
              required
              placeholder="请输入公司名称"
              class="w-full px-4 py-3 rounded-xl border border-gray-200 focus:border-primary-400 focus:ring-2 focus:ring-primary-100 outline-none transition-all"
            />
          </div>

          <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div>
              <label class="block text-sm font-medium text-gray-700 mb-2">
                联系人 <span class="text-red-500">*</span>
              </label>
              <input
                v-model="form.contact_person"
                type="text"
                required
                placeholder="请输入联系人姓名"
                class="w-full px-4 py-3 rounded-xl border border-gray-200 focus:border-primary-400 focus:ring-2 focus:ring-primary-100 outline-none transition-all"
              />
            </div>

            <div>
              <label class="block text-sm font-medium text-gray-700 mb-2">
                联系电话 <span class="text-red-500">*</span>
              </label>
              <input
                v-model="form.phone"
                type="tel"
                required
                placeholder="请输入联系电话"
                class="w-full px-4 py-3 rounded-xl border border-gray-200 focus:border-primary-400 focus:ring-2 focus:ring-primary-100 outline-none transition-all"
              />
            </div>
          </div>

          <div>
            <label class="block text-sm font-medium text-gray-700 mb-2">
              邮箱
            </label>
            <input
              v-model="form.email"
              type="email"
              placeholder="请输入邮箱地址"
              class="w-full px-4 py-3 rounded-xl border border-gray-200 focus:border-primary-400 focus:ring-2 focus:ring-primary-100 outline-none transition-all"
            />
          </div>

          <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div>
              <label class="block text-sm font-medium text-gray-700 mb-2">
                所属行业
              </label>
              <select
                v-model="form.industry"
                class="w-full px-4 py-3 rounded-xl border border-gray-200 focus:border-primary-400 focus:ring-2 focus:ring-primary-100 outline-none transition-all"
              >
                <option value="">请选择行业</option>
                <option value="汽车">汽车</option>
                <option value="电子">电子</option>
                <option value="医疗">医疗</option>
                <option value="制造">制造</option>
                <option value="其他">其他</option>
              </select>
            </div>

            <div>
              <label class="block text-sm font-medium text-gray-700 mb-2">
                客户状态
              </label>
              <select
                v-model="form.status"
                class="w-full px-4 py-3 rounded-xl border border-gray-200 focus:border-primary-400 focus:ring-2 focus:ring-primary-100 outline-none transition-all"
              >
                <option value="潜在客户">潜在客户</option>
                <option value="跟进中">跟进中</option>
                <option value="已成交">已成交</option>
                <option value="已流失">已流失</option>
              </select>
            </div>
          </div>
        </div>

        <!-- 详细信息 -->
        <div class="space-y-4">
          <h3 class="text-lg font-semibold text-gray-900 flex items-center gap-2">
            <FileText :size="20" class="text-primary-500" />
            详细信息
          </h3>

          <div>
            <label class="block text-sm font-medium text-gray-700 mb-2">
              公司地址
            </label>
            <input
              v-model="form.address"
              type="text"
              placeholder="请输入公司地址"
              class="w-full px-4 py-3 rounded-xl border border-gray-200 focus:border-primary-400 focus:ring-2 focus:ring-primary-100 outline-none transition-all"
            />
          </div>

          <div>
            <label class="block text-sm font-medium text-gray-700 mb-2">
              备注信息
            </label>
            <textarea
              v-model="form.notes"
              rows="4"
              placeholder="请输入备注信息..."
              class="w-full px-4 py-3 rounded-xl border border-gray-200 focus:border-primary-400 focus:ring-2 focus:ring-primary-100 outline-none transition-all resize-none"
            ></textarea>
          </div>
        </div>

        <!-- Actions -->
        <div class="flex items-center justify-end gap-3 pt-4 border-t border-gray-200">
          <button
            type="button"
            @click="$emit('close')"
            class="px-6 py-3 rounded-xl border border-gray-200 hover:bg-gray-50 transition-all font-semibold"
          >
            取消
          </button>
          <button
            type="submit"
            class="px-6 py-3 rounded-xl bg-gradient-to-r from-primary-500 to-accent-500 text-white hover:shadow-lg transition-all font-semibold"
          >
            {{ isEdit ? '保存修改' : '创建客户' }}
          </button>
        </div>
      </form>
    </div>
  </div>
</template>

<script setup>
import { ref, watch } from 'vue'
import { X, Building2, FileText } from 'lucide-vue-next'

const props = defineProps({
  customer: {
    type: Object,
    default: null
  },
  isEdit: {
    type: Boolean,
    default: false
  }
})

const emit = defineEmits(['close', 'save'])

// Form data
const form = ref({
  name: '',
  contact_person: '',
  phone: '',
  email: '',
  industry: '',
  status: '潜在客户',
  address: '',
  notes: ''
})

// Watch for customer prop changes
watch(() => props.customer, (newCustomer) => {
  if (newCustomer) {
    form.value = {
      name: newCustomer.name || '',
      contact_person: newCustomer.contact_person || '',
      phone: newCustomer.phone || '',
      email: newCustomer.email || '',
      industry: newCustomer.industry || '',
      status: newCustomer.status || '潜在客户',
      address: newCustomer.address || '',
      notes: newCustomer.notes || ''
    }
  }
}, { immediate: true })

// Handle form submit
const handleSubmit = () => {
  emit('save', form.value)
}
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
