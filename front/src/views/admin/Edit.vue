<script setup>
import AppLayout from '@/layouts/AppLayout.vue';

import { useGroupsStore, useUsersStore} from '@/stores'
import { reactive,watch, computed} from "vue"
import { useRoute } from 'vue-router';

const route = useRoute();
const urlId = route.params.id

const group = useGroupsStore()
const storeData = useUsersStore()


group.fetchAll()

storeData.fetchSingle(urlId)
storeData.useGroup(urlId)


const form = reactive({
    first_name : null,
    last_name : null,
    email : null,
    password : null,
    activated : 0,
    group: [],
    superuser:null,
    admin:null
});

watch(
  () => storeData.data, 
  (newPost) => {
    if (newPost) {
      form.first_name = newPost?.first_name || null
      form.last_name = newPost?.last_name || null
      form.email = newPost?.email || null
      form.activated = newPost?.activated || null
      form.activated = newPost?.activated || null
      let perms = {}
      try {
        perms = newPost.permissions ? JSON.parse(newPost.permissions) : {}
      } catch (e) {
        perms = {}
      }

      form.superuser = perms.superuser ?? 0
      form.admin = perms.admin ?? 0
    }
  },
  { immediate: true, deep: true }
)
watch(
  () => storeData.group, 
  (newPost) => {
    if (newPost) {
    form.group = newPost.map(g => g.group_id)
    }
  },
  { immediate: true, deep: true }
)

// ✅ computed: filter thanas dynamically
const filteredThanas = computed(() => {
    if(form.district_id !== storeData.data.district_id) {
        form.thana_id = 'Select Thana'
    }
  return thanas.data.filter(t => t.district_id == form.district_id)
  
})

const handleSubmit = () => {
    if(form.name === 'Select Division'){
        toast.error('Please Select A Division')
        return false
    }
    storeData.updateItem(urlId, form);
}
</script>
<template>
     <AppLayout>
    <div class="space-y-6">
        <!-- Page Header -->
        <div class="max-w-4xl mx-auto">
        <!-- <h1 class="text-3xl font-bold text-center mb-8 text-gray-800">{{posts.posts.title}}</h1> -->

        <!-- Blog Post Card -->
        <div class="card bg-base-100 shadow-xl overflow-hidden">
            <div class="card-body mx-auto">
                <!-- Post Title -->
                <h1 class="card-title text-3xl mb-2">User Update</h1>
                
                <!-- Meta Information -->
               
                <form @submit.prevent="handleSubmit">
                    <fieldset class="fieldset bg-base-200 border-base-300 rounded-box w-xs md:w-xl border p-4">
                        <legend class="fieldset-legend">User details</legend>
                        <div class="mb-2 md:grid grid-cols-6">
                            <label class="label col-span-1">First Name</label>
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