<script setup>
import AppLayout from '@/layouts/AppLayout.vue';

import { useDistrictsStore } from '@/stores'


const storeData = useDistrictsStore()

storeData.fetchAll()

const handleDelete = async (id) => {
    if(confirm('Are you Sure you want to delte')) {
        await storeData.deleteItem(id)   // delete from API
        await storeData.fetchAll()    // refresh list
    }
}
</script>

<template>
    <AppLayout>
    <div class="space-y-6">
        <!-- Page Header -->
        <div class="flex items-center justify-between">
            <div>
                <h1 class="text:xl font-bold lg:text-3xl">All Districts</h1>
                <!-- <p class="mt-1 text-base-content/70">Overview of your rent management system</p> -->
            </div>
        </div>

<!-- {{ posts.posts.items }} -->
        <!-- Main Content Grid -->
        <div class="grid grid-cols-1 gap-6 lg:grid-cols-1">
            <!-- Recent Transactions -->
            <div class="card bg-base-100 shadow-xl lg:col-span-2">
                <div class="card-body">
                    <!-- <h2 class="card-title">Recent Transactions</h2> -->
                     <RouterLink to="/districts/create" class="btn btn-accent w-64">Add New District</RouterLink>
                        <table class="table table-zebra">
                            <tbody>
                                <tr>
                                    <th>#</th>
                                    <th>Name</th>
                                    <th>Division</th>
                                    <th>Action</th>
                                </tr>
                                <tr v-for="(v, i) in storeData.data" :key="i">
                                    <td>{{i+1}}</td>
                                <td >
                                    {{v.name}}
                                </td>
                                <td>
                                    {{ v.division }}
                                </td>
                                <td :key="i" class="flex  gap-2">
                                    <RouterLink :to="`/districts/edit/${v.id}`" class="btn btn-dash btn-info"  >Edit</RouterLink>
                                    <button  @click="handleDelete(v.id)" class="btn btn-dash btn-error"  >Delete</button>
                                </td>
                            </tr>
                            </tbody>
                            
                        </table>
    
                </div>
            </div>

        </div>

    </div>
    </AppLayout>
</template>