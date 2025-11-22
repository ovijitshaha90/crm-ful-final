<script setup>
import AppLayout from '@/layouts/AppLayout.vue';

import { useCategoryStore } from '@/stores'


const category = useCategoryStore()

category.fetchCategories()

const handleDelete = async (id) => {
    // console.log(form);
    if(confirm('Are you Sure you want to delte')) {
        await category.deleteCategory(id)   // delete from API
        await category.fetchCategories()    // refresh list
    }
}
</script>

<template>
    <AppLayout>
    <div class="space-y-6">
        <!-- Page Header -->
        <div class="flex items-center justify-between">
            <div>
                <h1 class="text:xl font-bold lg:text-3xl">All Recource Category</h1>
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
                     <RouterLink to="/postcategories/create" class="btn btn-accent w-64">Add New Postcategory</RouterLink>
                        <table class="table table-zebra">
                            <tbody>
                                <tr>
                                    <th>#</th>
                                    <th>Name</th>
                                    <th>Description</th>
                                    <th>Action</th>
                                </tr>
                                <tr v-for="(v, i) in category.category" :key="i">
                                    <td>{{i+1}}</td>
                                <td >
                                    {{v.name}}
                                </td>
                                <td>
                                    {{ v.description }}
                                </td>
                                <td :key="i" class="flex justify-between gap-1">
                                    <RouterLink :to="`/postcategories/edit/${v.id}`" class="btn btn-dash btn-info"  >Edit</RouterLink>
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