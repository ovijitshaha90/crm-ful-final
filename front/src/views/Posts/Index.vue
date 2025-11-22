<script setup>
import AppLayout from '@/layouts/AppLayout.vue';

import { usePostsStore,useCategoryStore } from '@/stores'
import { reactive, computed, watch} from "vue"
import {debounce} from  "lodash";
import { useRoute } from 'vue-router';
const category = useCategoryStore()

category.fetchCategories()
const posts = usePostsStore()

posts.fetchPosts()
const route = useRoute();
const qCategoryuId = route.query.category_id


const form = reactive({
    search: null,
    cat : null
});

const paginate = reactive({
    total: null,
    current: null,
})
const visiblePages = computed(() => {
  const total = paginate.total
  const current = paginate.current
  const delta = 2
  const range = []
  const rangeWithDots = []

  // middle range
  for (let i = Math.max(2, current - delta); i <= Math.min(total - 1, current + delta); i++) {
    range.push(i)
  }

  // first
  if (current - delta > 2) {
    rangeWithDots.push("...")
  }

  rangeWithDots.unshift(1)
  rangeWithDots.push(...range)

  // last
  if (current + delta < total - 1) {
    rangeWithDots.push("...")
  }
  if (total > 1) {
    rangeWithDots.push(total)
  }

  return rangeWithDots
})
const  goTo = async(p) => {
  if (p === "..." || p < 1 || p > paginate.total) return
  paginate.current = p
  await posts.fetchPosts(p, {category_id:form.cat})
  // 🔹 Call your API here using page.value
}
const searBycategory = async() => {
    form.search = null
     await posts.fetchPosts(1, {category_id:form.cat})
} 

watch(
  () => form.search,
  debounce(async (value) => {
    await posts.fetchPosts(1, {
      category_id: form.cat,
      search: value
    })
  }, 500)
)
watch(
  () => posts.posts, 
  (newPost) => {
    if (newPost) {
      paginate.total = newPost?.pages || null
      paginate.current = newPost?.page || null
    }
  },
  { immediate: true, deep: true }
)

watch(
  () => category.category,
  async (cats) => {
     if(qCategoryuId !== 'undefined') {
        form.cat = qCategoryuId
    }
    if (cats.length > 0 && !form.cat) {
      form.cat = cats[0].id
    }
  },
  { immediate: true }
)

watch(() => qCategoryuId, 
  async(id) => {
    if(id !== 'undefined') {
        await posts.fetchPosts(1, {category_id:id})
    }
    
  },
  { immediate: true }
)

</script>

<template>
    <AppLayout>
    <div class="space-y-6">
        <!-- Page Header -->
        <div class="flex items-center justify-between">
            <div>
                <h1 class="text:xl font-bold lg:text-3xl">Find Resources</h1>
                <!-- <p class="mt-1 text-base-content/70">Overview of your rent management system</p> -->
            </div>
        </div>

<!-- {{ posts.posts.items }} -->
        <!-- Main Content Grid -->
        <div class="grid grid-cols-1 gap-6 lg:grid-cols-1">
            <!-- Recent Transactions -->
             <div class="card-header flex justify-end gap-2">
                <div class="mt-5 w-3/12">
                        <label class="label">Select Category </label>
                        <select   class="input w-full" v-model="form.cat" @change="searBycategory" >
                            <option  v-for="(v, i) in category.category" :key="i" :value="v.id">{{v.name}}</option>
                        </select>
                </div>
                <div class="mt-5 w-3/12">
                        <label class="label">Search</label>
                        <input type="text" class="input w-full" v-model="form.search">
                </div>
             </div>
            <div class="card bg-base-100 shadow-xl lg:col-span-2">
                <div class="card-body" v-if="posts.posts.items?.length !== 0">
                    <!-- <h2 class="card-title">Recent Transactions</h2> -->
                        <table class="table table-zebra">
                            <tbody>
                                <tr v-for="(v, i) in posts.posts.items">
                                <td :key="i" >
                                    <RouterLink :to="`blog/${v.id}`" v-html="v.title" ></RouterLink>
                                </td>
                            </tr>
                            </tbody>
                            
                        </table>
                        <div class="flex justify-end mt-5">
                             <div class="join ">
                                <button class="join-item btn"
                                :disabled="paginate.current === 1"
                                @click="goTo(paginate.current - 1)"
                                >«</button>
                                <button class="join-item btn"
                                 v-for="p in visiblePages"
                                :key="p"
                                :class="{ 'btn-active': p === paginate.current }"
                                @click="goTo(p)"
                                >{{p}}</button>
                                <button class="join-item btn"
                                :disabled="paginate.current === paginate.total"
                                @click="goTo(paginate.current + 1)"
                                >»</button>
                            </div>
                        </div>
                </div>
                <div class="card-body h-full" v-else>
                    <p class=" text-center">No Data Found</p>
                </div>
            </div>

        </div>

    </div>
    </AppLayout>
</template>