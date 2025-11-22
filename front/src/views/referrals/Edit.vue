<script setup>
import AppLayout from '@/layouts/AppLayout.vue';

import { useDistrictsStore, useThanasStore, useReferralsStore } from '@/stores'
import { reactive,watch, computed} from "vue"
import { useRoute } from 'vue-router';

const route = useRoute();
const urlId = route.params.id

const districts = useDistrictsStore()
const thanas = useThanasStore()
const storeData = useReferralsStore()


districts.fetchAll()
thanas.fetchAll()

storeData.fetchSingle(urlId)


const form = reactive({
    name : null,
    address : null,
    district_id : 'Select District',
    thana_id : 'Select Thana',
    thana: []
});

watch(
  () => storeData.data, 
  (newPost) => {
    if (newPost) {
      form.name = newPost?.name || null
      form.address = newPost?.address || null
      form.district_id = newPost?.district_id || null
      form.thana_id = newPost?.thana_id || null
      form.thana = thanas.data.filter(t => t.district_id == newPost?.district_id)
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
                <h1 class="card-title text-3xl mb-2">Edit Referral</h1>
                
                <!-- Meta Information -->
               
                <form @submit.prevent="handleSubmit">
                    <div class="md:w-xl md:flex  gap-2 mt-5" >
                        <label class="label md:text-wrap md:w-32">Name: </label>
                        <input type="text" class="input w-full" v-model="form.name">
                    </div>
                    <div class="md:w-xl md:flex  gap-2 mt-5">
                        <label class="label md:text-wrap md:w-32">Address: </label>
                        <input type="text" class="input w-full" v-model="form.address">
                    </div>
                    <div class="md:w-xl md:flex  gap-2 mt-5">
                        <label class="label md:text-wrap md:w-32">District:</label>
                        <select class="select w-full"   v-model="form.district_id" >
                            <option disabled  value="Select District">Select District</option>
                            <option v-for="(v, i) in districts.data" :value="v.id">{{v.name}}</option>
                        </select>
                    </div>
                    <div class="md:w-xl md:flex  gap-2 mt-5">
                        <label class="label md:text-wrap md:w-32">Thana:</label>
                        <select class="select w-full"   v-model="form.thana_id" >
                            <option disabled  value="Select Thana">Select Thana</option>
                            <option v-for="(v, i) in filteredThanas" :value="v.id">{{v.name}}</option>
                        </select>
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