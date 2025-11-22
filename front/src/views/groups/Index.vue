<script setup>
import AppLayout from '@/layouts/AppLayout.vue';

import { useGroupsStore} from '@/stores'
import moment from 'moment';

const storeData = useGroupsStore()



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
                <h1 class="text:xl font-bold lg:text-3xl">Group Management</h1>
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
                        <RouterLink to="/admin/groups/create" class="btn btn-accent  text-white">Add New Group</RouterLink>
                     </div>
                     
                        <table class="table table-zebra">
                            <tbody>
                                <tr>
                                    <th>#ID</th>
                                    <th>Name</th>
                                    <th># of Users</th>
                                    <th>Created AT</th>
                                    <th>Action</th>
                                </tr>
                                <tr v-for="(v, i) in storeData.data" :key="i">
                                    <td>{{v.id}}</td>
                                <td >{{v.name}}</td>
                                <td >{{ v.user_count }}</td>
                                <td >{{moment(v.created_at, "YYYYMMDD").fromNow()}}</td>
                                <td :key="i" class="flex  gap-2">
                                    <RouterLink :to="`/admin/groups/edit/${v.id}`" class="btn btn-dash btn-info"  >Edit</RouterLink>
                                    <button  @click="handleDelete(v.id)" class="btn btn-dash btn-error" >Delete</button>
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