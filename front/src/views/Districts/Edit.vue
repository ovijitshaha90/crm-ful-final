<script setup>
import AppLayout from '@/layouts/AppLayout.vue';

import { useDistrictsStore } from '@/stores'
import { reactive,watch} from "vue"
import { useRoute } from 'vue-router';

const route = useRoute();
const urlId = route.params.id

const storeData = useDistrictsStore()

storeData.fetchSingle(urlId)


const form = reactive({
    name : null,
    division : null
});

watch(
  () => storeData.data,
  (newPost) => {
    if (newPost) {
      form.name = newPost?.name || null
      form.division = newPost?.division || null
    }
  },
  { immediate: true, deep: true }
)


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
        <!-- <pre>{{category.category.name }}</pre> -->
    <div class="space-y-6">
        <!-- Page Header -->
        <div class="max-w-4xl mx-auto">
        <!-- <h1 class="text-3xl font-bold text-center mb-8 text-gray-800">{{posts.posts.title}}</h1> -->

        <!-- Blog Post Card -->
        <div class="card bg-base-100 shadow-xl overflow-hidden">
            <div class="card-body mx-auto">
                <!-- Post Title -->
                <h1 class="card-title text-3xl mb-2">Edit District</h1>
                
                <!-- Meta Information -->
               
                <form @submit.prevent="handleSubmit">
                    <div class="md:w-xl md:flex  gap-2 mt-5">
                        <label class="label md:text-wrap md:w-32">Division:</label>
                        <select class="select w-full"   v-model="form.name">
                            <option disabled  value="Select Division">Select Division</option>
                            <option value="Dhaka">Dhaka</option>
                            <option value="Khulna">Khulna</option>
                            <option value="Rajshahi">Rajshahi</option>
                            <option value="Rangpur">Rangpur</option>
                            <option value="Sylhet">Sylhet</option>
                            <option value="Rajshahi">Rajshahi</option>                
                            <option value="Barisal">Barisal</option>
                            <option value="Chittagong">Chittagong</option>
                        </select>
                    </div>
                    <div class="md:w-xl md:flex  gap-2 mt-5">
                        <label class="label md:text-wrap md:w-32">District Name: </label>
                        <input type="text" class="input w-full" v-model="form.division">
                    </div>

                    
                    <div class="mt-5">
                        <button type="submit"  class="btn btn-accent w-full text-white">Submit</button>
                    </div>
                </form>
            </div>
        </div>
        
    </div>
    </div>
    </AppLayout>
</template>