import { createRouter, createWebHistory } from 'vue-router'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {path: '/', redirect: '/manager/home'},

    {path: '/manager',name: 'Layout',
      component: () => import('@/layouts/layout.vue'),
      children: [
        {path: 'home', name: 'home', component: () => import('@/views/home.vue')},
        {path: 'lab', name: 'lab', component: () => import('@/views/lab.vue')}
      ]
    },

    {path: '/login', name: 'login', component: () => import('@/views/login.vue')},

    {path: '/register', name: 'register', component: () => import('@/views/register.vue')},
  ]
})

import { getToken } from '@/utils/authentication'

router.beforeEach((to, from) => {
  const token = getToken()

  if (to.path === '/login' || to.path === '/register') {
    return true
  } else {
    return token ? true : '/login'
  }
})

export default router
