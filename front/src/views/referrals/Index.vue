<script setup>
import AppLayout from '@/layouts/AppLayout.vue';

import { useReferralsStore} from '@/stores'


const storeData = useReferralsStore()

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
                <h1 class="text:xl font-bold lg:text-3xl">All Referrals</h1>
                <!-- <p class="mt-1 text-base-content/70">Overview of your rent management system</p> -->
            </div>
        </div>

        <!-- Main Content Grid -->
        <div class="grid grid-cols-1 gap-6 lg:grid-cols-1">
            <!-- Recent Transactions -->
            <div class="card bg-base-100 shadow-xl lg:col-span-2">
                <div class="card-body">
                    <!-- <h2 class="card-title">Recent Transactions</h2> -->
                     <RouterLink to="/referrals/create" class="btn btn-accent w-64">Add New Referrals</RouterLink>
                        <table class="table table-zebra">
                            <tbody>
                                <tr>
                                    <th>#</th>
                                    <th>Name</th>
                                    <th>Address</th>
                                    <th>District ID</th>
                                    <th>Distric Name</th>
                                    <th>Thana ID</th>
                                    <th>Thana Name</th>
                                    <th>Action</th>
                                </tr>
                                <tr v-for="(v, i) in storeData.data" :key="i">
                                    <td>{{i+1}}</td>
                                <td >
                                    {{v.name}}
                                </td>
                                <td >
                                    {{v.address}}
                                </td>
                                <td >
                                    {{v.district_id}}
                                </td>
                                <td>
                                    {{ v.district_name }}
                                </td>
                                <td >
                                    {{v.thana_id}}
                                </td>
                                <td>
                                    {{ v.thana_name }}
                                </td>
                                <td :key="i" class="flex  gap-2">
                                    <RouterLink :to="`/referrals/edit/${v.id}`" class="btn btn-dash btn-info"  >Edit</RouterLink>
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