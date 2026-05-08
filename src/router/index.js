import { createRouter, createWebHistory } from 'vue-router'
import Dashboard from '../views/Dashboard.vue'
import Customers from '../views/Customers.vue'
import CustomerDetail from '../views/CustomerDetail.vue'
import Search from '../views/Search.vue'
import ChatImport from '../views/ChatImport.vue'
import Leads from '../views/Leads.vue'
import Cases from '../views/Cases.vue'
import Settings from '../views/Settings.vue'

const routes = [
  {
    path: '/',
    name: 'Dashboard',
    component: Dashboard,
    meta: { title: '仪表盘' }
  },
  {
    path: '/customers',
    name: 'Customers',
    component: Customers,
    meta: { title: '客户列表' }
  },
  {
    path: '/customers/:id',
    name: 'CustomerDetail',
    component: CustomerDetail,
    meta: { title: '客户详情' }
  },
  {
    path: '/search',
    name: 'Search',
    component: Search,
    meta: { title: '智能搜索' }
  },
  {
    path: '/chat-import',
    name: 'ChatImport',
    component: ChatImport,
    meta: { title: '聊天记录导入' }
  },
  {
    path: '/leads',
    name: 'Leads',
    component: Leads,
    meta: { title: '线索雷达' }
  },
  {
    path: '/cases',
    name: 'Cases',
    component: Cases,
    meta: { title: '案例库' }
  },
  {
    path: '/settings',
    name: 'Settings',
    component: Settings,
    meta: { title: '系统设置' }
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router
