<template>
  <aside class="fixed left-0 top-0 h-screen w-64 glass-card m-4 p-6 flex flex-col">
    <!-- Logo -->
    <div class="mb-8">
      <h1 class="text-2xl font-display font-bold gradient-text">销售助手</h1>
      <p class="text-sm text-gray-500 mt-1">Sales Copilot</p>
    </div>

    <!-- Navigation -->
    <nav class="flex-1 space-y-2">
      <router-link
        v-for="item in navItems"
        :key="item.path"
        :to="item.path"
        class="nav-item"
        :class="{ 'active': isActive(item.path) }"
      >
        <component :is="item.icon" :size="20" />
        <span>{{ item.label }}</span>
      </router-link>
    </nav>

    <!-- User Profile -->
    <div class="pt-6 border-t border-gray-200">
      <div class="flex items-center gap-3">
        <div class="w-10 h-10 rounded-full bg-gradient-to-br from-primary-400 to-accent-400 flex items-center justify-center text-white font-semibold">
          {{ userInitial }}
        </div>
        <div class="flex-1">
          <p class="text-sm font-semibold text-gray-800">{{ userName }}</p>
          <p class="text-xs text-gray-500">销售顾问</p>
        </div>
      </div>
    </div>
  </aside>
</template>

<script setup>
import { computed } from 'vue'
import { useRoute } from 'vue-router'
import {
  LayoutDashboard,
  Users,
  Search,
  Radar,
  FolderOpen,
  Settings
} from 'lucide-vue-next'

const route = useRoute()

const navItems = [
  { path: '/', label: '仪表盘', icon: LayoutDashboard },
  { path: '/customers', label: '客户列表', icon: Users },
  { path: '/search', label: '智能搜索', icon: Search },
  { path: '/leads', label: '线索雷达', icon: Radar },
  { path: '/cases', label: '案例库', icon: FolderOpen },
  { path: '/settings', label: '系统设置', icon: Settings },
]

const userName = '销售顾问'
const userInitial = computed(() => userName.charAt(0))

const isActive = (path) => {
  if (path === '/') {
    return route.path === '/'
  }
  return route.path.startsWith(path)
}
</script>

<style scoped>
.nav-item {
  @apply flex items-center gap-3 px-4 py-3 rounded-xl text-gray-600 hover:text-gray-900 hover:bg-white/60 transition-all duration-200 cursor-pointer;
}

.nav-item.active {
  @apply bg-gradient-to-r from-primary-50 to-accent-50 text-primary-600 font-semibold shadow-sm;
}

.nav-item:hover {
  transform: translateX(4px);
}
</style>
