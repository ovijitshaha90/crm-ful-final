<script setup>
import AppLayout from '@/layouts/AppLayout.vue';

import { useGroupsStore } from '@/stores'
import { reactive,watch, computed} from "vue"
import { useRoute } from 'vue-router';

const route = useRoute();
const urlId = route.params.id

const storeData = useGroupsStore()


storeData.fetchSingle(urlId)


const form = reactive({
    name : null,
    permissions : 0,
});

watch(
  () => storeData.data, 
  (newPost) => {
    if (newPost) {
      form.name = newPost?.name || null
      form.permissions = storeData.data.permissions ? JSON.parse(storeData.data.permissions).admin : 0 
    }
  },
  { immediate: true, deep: true }
)


const handleSubmit = () => {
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
                <h1 class="card-title text-3xl mb-2">Group Update </h1>
                
                <!-- Meta Information -->
               
                <form @submit.prevent="handleSubmit">
                    <fieldset class="fieldset bg-base-200 border-base-300 rounded-box w-xs md:w-xl border p-4">
                        <legend class="fieldset-legend">Group details</legend>
                        <div class="md:w-xl md:flex  gap-2 mt-5">
                            <label class="label md:text-wrap md:w-32">Name</label>
                        <input type="text" class="input w-full" placeholder="Name" v-model="form.name" />
                        </div>
                        

                    </fieldset>
                    <fieldset class="fieldset bg-base-200 border-base-300 rounded-box w-xs md:w-xl border p-4">
                        <legend class="fieldset-legend">Permissions</legend>

                        <div class="md:w-xl md:flex  gap-2 mt-5">
                            <label class="label"><input type="radio" name="radio-6" class="radio radio-accent" v-model="form.permissions" value="1" /> Allow</label>
                            <label class="label">
                            <input type="radio" name="radio-6" class="radio radio-accent" v-model="form.permissions"  value="0" /> Deny</label>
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