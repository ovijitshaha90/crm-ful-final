<script setup>
import AppLayout from '@/layouts/AppLayout.vue';

import {  useUsersStore, useAuthStore} from '@/stores'
import moment from 'moment';
import { reactive, computed, watch} from 'vue'

const storeData = useUsersStore()

const user = useAuthStore()

storeData.fetchAll()


const paginate = reactive({
    total : null,
    current: null,
})

// Generate visible pagination buttons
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
  await storeData.fetchAll(p)
  // 🔹 Call your API here using page.value
}
const includDelete = async() => {
     await storeData.fetchAll(paginate.current, {withTrashed:true})
} 
const onlyDelete = async() => {
     await storeData.fetchAll(paginate.current, {onlyTrashed:true})
} 
const handleDelete = async (id,type) => {
    if(confirm('Are you Sure you want to delte')) {
        await storeData.deleteItem(id, type)   
        await storeData.fetchAll()    
    }
}


watch(
  () => storeData.data, 
  (newPost) => {
    if (newPost) {
      paginate.total = newPost?.pages || null
      paginate.current = newPost?.page || null
      
    }
  },
  { immediate: true, deep: true }
)


</script>

<template>
    <AppLayout>
    <div v-if="storeData.loading">
      loading.....
    </div>
    <div class="space-y-6" v-else>
        <!-- Page Header -->
        <div class="flex items-center justify-between">
            <div>
                <h1 class="text:xl font-bold lg:text-3xl">User Management</h1>
                <!-- <p class="mt-1 text-base-content/70">Overview of your rent management system</p> -->
            </div>
        </div>
        <!-- Main Content Grid -->
        <div class="grid grid-cols-1 gap-6 lg:grid-cols-1">
            <!-- Recent Transactions -->
            <div class="card bg-base-100 shadow-xl lg:col-span-2">
                <div class="card-body">
                    <!-- <h2 class="card-title">Recent Transactions</h2> -->
                     <div class="flex gap-2">
                        <button class="btn btn-info text-white" @click="includDelete">Include Deleted Users</button>
                        <button class="btn btn-info text-white" @click="onlyDelete">Include Only Deleted Users</button>
                        <RouterLink to="/admin/users/create" class="btn btn-accent w-64 text-white">Add New User</RouterLink>
                     </div>
                        <table class="table table-zebra">
                            <tbody>
                                <tr>
                                    <th>#</th>
                                    <th>First Name</th>
                                    <th>Last Name</th>
                                    <th>Email</th>
                                    <th>Activated</th>
                                    <th>Created AT</th>
                                    <th>Action</th>
                                </tr>
                                <tr v-for="(v, i) in storeData?.data?.items" :key="i">
                                    <td>{{i+1}}</td>
                                <td >{{v.first_name}}</td>
                                <td >{{v.last_name}}</td>
                                <td >{{v.email}}</td>
                                <td >{{v.activated ? 'Yes':'No'}}</td>
                                <td >{{moment(v.created_at, "YYYYMMDD").fromNow()}}</td>
                                <td :key="i" class="flex  gap-2">
                                    <RouterLink :to="`/admin/users/edit/${v.id}`" class="btn btn-dash btn-info"  >Edit</RouterLink>
                                    <button  @click="handleDelete(v.id, type=v.deleted_at !==null?'Restore': 'Delete')" class="btn btn-dash btn-error" :disabled="user.user?.id === v.id? true : false" v-html="v.deleted_at !==null?'Restore': 'Delete'"></button>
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
            </div>

        </div>

    </div>
    </AppLayout>
</template>