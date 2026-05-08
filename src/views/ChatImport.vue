<template>
  <div class="space-y-6 animate-fade-in">
    <!-- Header -->
    <div>
      <h1 class="text-4xl font-display font-bold text-gray-900 mb-2">微信聊天记录导入</h1>
      <p class="text-gray-600">导入微信聊天记录，自动创建客户档案并支持智能搜索</p>
    </div>

    <!-- 使用指南 -->
    <div class="glass-card p-6">
      <h2 class="text-xl font-semibold text-gray-900 mb-4 flex items-center gap-2">
        <HelpCircle :size="24" class="text-primary-500" />
        如何导出微信聊天记录？
      </h2>
      <div class="space-y-3 text-gray-700">
        <div class="flex items-start gap-3">
          <span class="flex-shrink-0 w-6 h-6 rounded-full bg-primary-100 text-primary-600 flex items-center justify-center text-sm font-semibold">1</span>
          <p>打开微信PC版，找到要导出的聊天</p>
        </div>
        <div class="flex items-start gap-3">
          <span class="flex-shrink-0 w-6 h-6 rounded-full bg-primary-100 text-primary-600 flex items-center justify-center text-sm font-semibold">2</span>
          <p>点击聊天窗口右上角的"..."，选择"聊天记录备份与迁移"</p>
        </div>
        <div class="flex items-start gap-3">
          <span class="flex-shrink-0 w-6 h-6 rounded-full bg-primary-100 text-primary-600 flex items-center justify-center text-sm font-semibold">3</span>
          <p>选择"导出聊天记录"，保存为文本文件（.txt）</p>
        </div>
        <div class="flex items-start gap-3">
          <span class="flex-shrink-0 w-6 h-6 rounded-full bg-primary-100 text-primary-600 flex items-center justify-center text-sm font-semibold">4</span>
          <p>在下方上传导出的文本文件</p>
        </div>
      </div>
    </div>

    <!-- 文件上传区域 -->
    <div class="glass-card p-8">
      <div
        @dragover.prevent="isDragging = true"
        @dragleave.prevent="isDragging = false"
        @drop.prevent="handleDrop"
        :class="[
          'border-2 border-dashed rounded-2xl p-12 text-center transition-all',
          isDragging ? 'border-primary-500 bg-primary-50' : 'border-gray-300 hover:border-primary-400'
        ]"
      >
        <Upload :size="48" class="mx-auto text-gray-400 mb-4" />
        <p class="text-lg font-semibold text-gray-900 mb-2">拖拽文件到这里，或点击选择文件</p>
        <p class="text-sm text-gray-500 mb-4">支持 .txt 格式的微信聊天记录文件</p>
        <input
          ref="fileInput"
          type="file"
          accept=".txt"
          @change="handleFileSelect"
          class="hidden"
        />
        <button
          @click="$refs.fileInput.click()"
          class="px-6 py-3 bg-gradient-to-r from-primary-500 to-accent-500 text-white rounded-xl hover:shadow-lg transition-all font-semibold"
        >
          选择文件
        </button>
      </div>

      <!-- 选中的文件 -->
      <div v-if="selectedFile" class="mt-6 p-4 bg-gray-50 rounded-xl flex items-center justify-between">
        <div class="flex items-center gap-3">
          <FileText :size="24" class="text-primary-500" />
          <div>
            <p class="font-semibold text-gray-900">{{ selectedFile.name }}</p>
            <p class="text-sm text-gray-500">{{ formatFileSize(selectedFile.size) }}</p>
          </div>
        </div>
        <button
          @click="selectedFile = null"
          class="text-gray-400 hover:text-red-500 transition-colors"
        >
          <X :size="20" />
        </button>
      </div>

      <!-- 上传按钮 -->
      <div v-if="selectedFile" class="mt-6 flex justify-end">
        <button
          @click="uploadFile"
          :disabled="uploading"
          class="px-8 py-3 bg-gradient-to-r from-primary-500 to-accent-500 text-white rounded-xl hover:shadow-lg transition-all font-semibold disabled:opacity-50 disabled:cursor-not-allowed flex items-center gap-2"
        >
          <Upload :size="20" v-if="!uploading" />
          <RefreshCw :size="20" class="animate-spin" v-else />
          {{ uploading ? '导入中...' : '开始导入' }}
        </button>
      </div>
    </div>

    <!-- 导入进度 -->
    <div v-if="uploading" class="glass-card p-6">
      <div class="flex items-center gap-4">
        <RefreshCw :size="24" class="text-primary-500 animate-spin" />
        <div class="flex-1">
          <p class="font-semibold text-gray-900">正在导入聊天记录...</p>
          <p class="text-sm text-gray-500">请稍候，正在解析和保存数据</p>
        </div>
      </div>
    </div>

    <!-- 导入结果 -->
    <div v-if="importResult" class="glass-card p-6">
      <div class="flex items-start gap-4">
        <CheckCircle :size="32" class="text-green-500 flex-shrink-0" />
        <div class="flex-1">
          <h3 class="text-xl font-semibold text-gray-900 mb-4">导入成功！</h3>
          <div class="grid grid-cols-2 md:grid-cols-4 gap-4 mb-6">
            <div class="bg-gray-50 rounded-xl p-4">
              <p class="text-sm text-gray-500 mb-1">客户名称</p>
              <p class="text-lg font-semibold text-gray-900">{{ importResult.customer_name }}</p>
            </div>
            <div class="bg-gray-50 rounded-xl p-4">
              <p class="text-sm text-gray-500 mb-1">导入消息</p>
              <p class="text-lg font-semibold text-green-600">{{ importResult.imported_count }}</p>
            </div>
            <div class="bg-gray-50 rounded-xl p-4">
              <p class="text-sm text-gray-500 mb-1">跳过消息</p>
              <p class="text-lg font-semibold text-gray-600">{{ importResult.skipped_count }}</p>
            </div>
            <div class="bg-gray-50 rounded-xl p-4">
              <p class="text-sm text-gray-500 mb-1">总消息数</p>
              <p class="text-lg font-semibold text-primary-600">{{ importResult.total_messages }}</p>
            </div>
          </div>
          <div class="flex gap-3">
            <button
              @click="goToCustomer"
              class="px-6 py-2 bg-primary-500 text-white rounded-xl hover:shadow-lg transition-all font-semibold"
            >
              查看客户详情
            </button>
            <button
              @click="resetImport"
              class="px-6 py-2 border border-gray-200 rounded-xl hover:bg-gray-50 transition-all font-semibold"
            >
              继续导入
            </button>
          </div>
        </div>
      </div>
    </div>

    <!-- 错误提示 -->
    <Transition name="toast">
      <div
        v-if="showError"
        class="fixed bottom-8 right-8 bg-red-500 text-white px-6 py-3 rounded-lg shadow-lg flex items-center gap-2 z-50"
      >
        <AlertCircle :size="20" />
        <span>{{ errorMessage }}</span>
      </div>
    </Transition>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { Upload, FileText, X, RefreshCw, CheckCircle, AlertCircle, HelpCircle } from 'lucide-vue-next'

const router = useRouter()

const isDragging = ref(false)
const selectedFile = ref(null)
const uploading = ref(false)
const importResult = ref(null)
const showError = ref(false)
const errorMessage = ref('')

const handleDrop = (e) => {
  isDragging.value = false
  const files = e.dataTransfer.files
  if (files.length > 0) {
    handleFile(files[0])
  }
}

const handleFileSelect = (e) => {
  const files = e.target.files
  if (files.length > 0) {
    handleFile(files[0])
  }
}

const handleFile = (file) => {
  if (!file.name.endsWith('.txt')) {
    showErrorToast('只支持 .txt 格式的文件')
    return
  }
  selectedFile.value = file
}

const formatFileSize = (bytes) => {
  if (bytes < 1024) return bytes + ' B'
  if (bytes < 1024 * 1024) return (bytes / 1024).toFixed(2) + ' KB'
  return (bytes / (1024 * 1024)).toFixed(2) + ' MB'
}

const uploadFile = async () => {
  if (!selectedFile.value) return

  uploading.value = true
  importResult.value = null

  try {
    const formData = new FormData()
    formData.append('file', selectedFile.value)

    const response = await fetch('http://localhost:8000/api/v1/chats/import', {
      method: 'POST',
      body: formData
    })

    if (response.ok) {
      const result = await response.json()
      importResult.value = result
      selectedFile.value = null
    } else {
      const error = await response.json()
      showErrorToast(error.detail || '导入失败')
    }
  } catch (error) {
    console.error('Upload error:', error)
    showErrorToast('网络错误，请检查后端服务')
  } finally {
    uploading.value = false
  }
}

const goToCustomer = () => {
  if (importResult.value) {
    router.push(`/customers/${importResult.value.customer_id}`)
  }
}

const resetImport = () => {
  importResult.value = null
  selectedFile.value = null
}

const showErrorToast = (message) => {
  errorMessage.value = message
  showError.value = true
  setTimeout(() => {
    showError.value = false
  }, 3000)
}
</script>

<style scoped>
.toast-enter-active,
.toast-leave-active {
  transition: all 0.3s ease;
}

.toast-enter-from {
  transform: translateX(100%);
  opacity: 0;
}

.toast-leave-to {
  transform: translateX(100%);
  opacity: 0;
}
</style>
