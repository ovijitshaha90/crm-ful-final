<script setup>
import AppLayout from '@/layouts/AppLayout.vue';

import { useGroupsStore, useUsersStore } from '@/stores'
import { reactive,watch} from "vue"
import { toast } from 'vue3-toastify'

const group = useGroupsStore()
const storeData = useUsersStore()


group.fetchAll()

const form = reactive({
    first_name : null,
    last_name : null,
    email : null,
    password : null,
    activated : 0,
    group: [],
    superuser:-1,
    admin:0

});

const props = defineProps({
    stats: Array,
    recentTransactions: Array,
    propertyOccupancy: Array,
    recentMaintenanceRequest: Array,
});


watch(
  () => form.district_id,
  (data) => {
    form.thana = thanas.data.filter(t => t.district_id == data)
  },
//   { immediate: true, deep: true }
)
const handleSubmit = () => {
    if(form.name === 'Select District'){
        toast.error('Please Select A District')
        return false
    }
    if(form.name === 'Select Thana'){
        toast.error('Please Select A Thana')
        return false
    }
    storeData.addItem(form);
}
</script>
<style >
  .prose ul { margin: 0.6rem 0 !important; padding-left: 1.25rem !important; list-style: disc !important; }
  .prose ul > li { margin: 0.25rem 0; line-height: 1.6; }
</style>
<template>
    <AppLayout>
    <div class="space-y-6">
        <!-- Page Header -->
        <div class="max-w-4xl mx-auto">
        <!-- <h1 class="text-3xl font-bold text-center mb-8 text-gray-800">{{posts.posts.title}}</h1> -->
        <!-- Blog Post Card -->
        <div class="card bg-base-100 shadow-xl overflow-hidden w-xs md:w-4xl">
            <div class="card-body mx-auto">
                <!-- Post Title -->
                <h1 class="card-title text-3xl mb-2">Create New User</h1>
                <!-- Meta Information -->
                <form @submit.prevent="handleSubmit">
                    <fieldset class="fieldset bg-base-200 border-base-300 rounded-box w-xs md:w-xl border p-4">
                        <legend class="fieldset-legend">User details</legend>
                        <div class="mb-2 md:grid grid-cols-6">
                            <label class="label col-span-1 ">First Name</label>
                            <input type="text" class="input col-span-5 w-full" placeholder="First Name" v-model="form.first_name" />
                        </div>
                        <div class="mb-2 md:grid grid-cols-6">
                            <label class="label col-span-1">Last Name</label>
                            <input type="text" class="input col-span-5 w-full" placeholder="Last Name" v-model="form.last_name" />
                        </div>
                        <div class="mb-2 md:grid grid-cols-6">
                            <label class="label col-span-1">Email</label>
                            <input type="text" class="input col-span-5 w-full" placeholder="Email" v-model="form.email" />
                        </div>
                        <div class="mb-2 md:grid grid-cols-6">
                            <label class="label col-span-1">Password</label>
                            <input type="password" class="input col-span-5 w-full" placeholder="Password" v-model="form.password" />
                        </div>
                        <div class="mb-2 md:grid grid-cols-6" >
                            <label class="label col-span-1">User Activated</label>
                            <select class="select col-span-5 w-full"   v-model="form.activated" >
                                <option value="0">No</option>
                                <option value="1">Yes</option>
                            </select>
                        </div>
                        <div class="mb-2 md:grid grid-cols-6" >
                            <label class="label col-span-1">Groups</label>
                            <select class="select h-24 col-span-5 w-full"   v-model="form.group" multiple style="background-image: none;" >
                                <option :value="v.id" v-for="(v,i) in group.data">{{v.name}}</option>
                            </select>
                        </div>

                    </fieldset>
                    <fieldset class="fieldset bg-base-200 border-base-300 rounded-box w-xs md:w-xl border p-4">
                        <legend class="fieldset-legend">Global Permissions</legend>
                        <h3>Super User</h3>
                        <div class="flex gap-2">
                            <label class="label"><input type="radio"  class="radio radio-accent" v-model="form.superuser" value="1" /> Allow</label>
                            <label class="label">
                            <input type="radio"  class="radio radio-accent" v-model="form.superuser"  value="-1" /> Deny</label>
                        </div>
                    </fieldset>
                    <fieldset class="fieldset bg-base-200 border-base-300 rounded-box w-xs md:w-xl border p-4">
                        <legend class="fieldset-legend">Admin Permissions</legend>
                        <h3> Admin Rights </h3>
                        <div class="flex gap-2">
                            <label class="label"><input type="radio"  class="radio radio-accent" v-model="form.admin" value="1" /> Allow</label>
                            <label class="label">
                            <input type="radio"  class="radio radio-accent" v-model="form.admin"  value="-1" /> Deny</label>
                            <label class="label">
                            <input type="radio"  class="radio radio-accent" v-model="form.admin"  value="0" /> Inherit</label>
                        </div>
                    </fieldset>
                    
                    <div class="mt-5">
                        <button type="submit"  class="btn btn-accent">Submit</button>
                    </div>
                </form>
            </div>
        </div>
        
    </div>
    </div>
    </AppLayout>
</template>