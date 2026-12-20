import { createRouter, createWebHashHistory } from 'vue-router'
import HomeView from '../views/HomeView.vue'

// 使用 hash 模式：GitHub Pages 沒有伺服器端路由，重新整理才不會 404
export default createRouter({
  history: createWebHashHistory(),
  routes: [
    { path: '/', name: 'home', component: HomeView },
    { path: '/web-design', name: 'web-design', component: () => import('../views/WebDesignView.vue') },
    { path: '/about', name: 'about', component: () => import('../views/AboutView.vue') },
    { path: '/contact', name: 'contact', component: () => import('../views/ContactView.vue') },
  ],
  // 換頁時立刻回到頂端（不用平滑捲動，才不會和選單的捲動互相干擾）
  scrollBehavior: () => ({ top: 0, behavior: 'instant' }),
})
