import AuthView from '@/views/AuthView.vue'
import Dashboard from '@/views/Dashboard.vue';
import { createRouter, createWebHistory } from 'vue-router'
import { useAuthStore } from '@/stores/auth'
import PostIndex from '@/views/Posts/Index.vue';
import PostShow from '@/views/Posts/Show.vue';
import PostCreate from '@/views/Posts/Create.vue';
import PostEdit from '@/views/Posts/Edit.vue';
import CatIndex from '@/views/Category/Index.vue';
import CatCreate from '@/views/Category/Create.vue';
import CatEdit from '@/views/Category/Edit.vue';
import DistIndex from '@/views/Districts/Index.vue';
import DistCreate from '@/views/Districts/Create.vue';
import DistEdit from '@/views/Districts/Edit.vue';
import ThanaIndex from '@/views/Thanas/Index.vue';
import ThanaCreate from '@/views/Thanas/Create.vue';
import ThanaEdit from '@/views/Thanas/Edit.vue';



const routes = [
  {
    path: '/login',
    name: '',
    component: AuthView
  },
  {
    path: '/',
    name: 'login',
    component: Dashboard,
    meta: { requiresAuth: true } 
  },
  {
    path: '/resources',
    name: 'resources',
    component: PostIndex,
    meta: { requiresAuth: true } 
  },
  {
    path: '/blog/create',
    name: 'blog.create',
    component: PostCreate,
    meta: { requiresAuth: true } 
  },
  {
    path: '/blog/:slug',
    name: 'blog',
    component: PostShow,
    meta: { requiresAuth: true } 
  },
  {
    path: '/blog/:slug/edit',
    name: 'blog.edit',
    component: PostEdit,
    meta: { requiresAuth: true } 
  },
  {
    path: '/postcategories',
    name: 'category',
    component: CatIndex,
    meta: { requiresAuth: true } 
  },
  {
    path: '/postcategories/create',
    name: 'category-create',
    component: CatCreate,
    meta: { requiresAuth: true } 
  },
  {
    path: '/postcategories/edit/:id',
    name: 'category-edit',
    component: CatEdit,
    meta: { requiresAuth: true } 
  },
  {
    path: '/districts',
    name: 'districts',
    component: DistIndex,
    meta: { requiresAuth: true } 
  },
  {
    path: '/districts/create',
    name: 'districts-create',
    component: DistCreate,
    meta: { requiresAuth: true } 
  },
  {
    path: '/districts/edit/:id',
    name: 'districts-edit',
    component: DistEdit,
    meta: { requiresAuth: true } 
  },
  {
    path: '/thanas',
    name: 'thanas',
    component: ThanaIndex,
    meta: { requiresAuth: true } 
  },
  {
    path: '/thanas/create',
    name: 'thanas-create',
    component: ThanaCreate,
    meta: { requiresAuth: true } 
  },
  {
    path: '/thanas/edit/:id',
    name: 'thanas-edit',
    component: ThanaEdit,
    meta: { requiresAuth: true } 
  },
  {
    path: '/camps',
    name: 'camps',
    component: () => import('@/views/Camps/Index.vue'),
    meta: { requiresAuth: true } 
  },
  {
    path: '/camps/create',
    name: 'camps-create',
    component: () => import('@/views/Camps/Create.vue'),
    meta: { requiresAuth: true } 
  },
  {
    path: '/camps/edit/:id',
    name: 'camps-edit',
    component: () => import('@/views/Camps/Edit.vue'),
    meta: { requiresAuth: true } 
  },
  {
    path: '/referrals',
    name: 'referrals',
    component: () => import('@/views/referrals/Index.vue'),
    meta: { requiresAuth: true } 
  },
  {
    path: '/referrals/create',
    name: 'referrals-create',
    component: () => import('@/views/referrals/Create.vue'),
    meta: { requiresAuth: true } 
  },
  {
    path: '/referrals/edit/:id',
    name: 'referrals-edit',
    component: () => import('@/views/referrals/Edit.vue'),
    meta: { requiresAuth: true } 
  },
  {
    path: '/admin/users',
    name: 'users',
    component: () => import('@/views/admin/Index.vue'),
    meta: { requiresAuth: true } 
  },
  {
    path: '/admin/users/create',
    name: 'users-create',
    component: () => import('@/views/admin/Create.vue'),
    meta: { requiresAuth: true } 
  },
  {
    path: '/admin/users/edit/:id',
    name: 'users-edit',
    component: () => import('@/views/admin/Edit.vue'),
    meta: { requiresAuth: true } 
  },
  {
    path: '/admin/groups',
    name: 'groups',
    component: () => import('@/views/groups/Index.vue'),
    meta: { requiresAuth: true } 
  },
  {
    path: '/admin/groups/create',
    name: 'groups-create',
    component: () => import('@/views/groups/Create.vue'),
    meta: { requiresAuth: true } 
  },
  {
    path: '/admin/groups/edit/:id',
    name: 'groups-edit',
    component: () => import('@/views/groups/Edit.vue'),
    meta: { requiresAuth: true } 
  },
  {
    path: '/callerinfos',
    name: 'callerinfos',
    component: () => import('@/views/Caller/Index.vue'),
    meta: { requiresAuth: true } 
  },
  {
    path: '/callerinfos/create',
    name: 'callerinfos-create',
    component: () => import('@/views/Caller/Create.vue'),
    meta: { requiresAuth: true } 
  },
  {
    path: '/callerinfos/edit/:id',
    name: 'callerinfos-edit',
    component: () => import('@/views/Caller/Edit.vue'),
    meta: { requiresAuth: true } 
  },
  {
    path: '/reports',
    name: 'callerinfos-reports',
    component: () => import('@/views/Caller/Reports.vue'),
    meta: { requiresAuth: true } 
  },
  {
    path: '/location_reports',
    name: 'callerinfos-location_reports',
    component: () => import('@/views/Caller/LocationReports.vue'),
    meta: { requiresAuth: true } 
  },

]

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes,
});

// Navigation guard for protected routes
router.beforeEach((to, from, next) => {
  const authStore = useAuthStore()
  
  if (to.meta.requiresAuth && !authStore.isAuthenticated) {
    next('/login')
  } else {
    next()
  }
})

export default router;