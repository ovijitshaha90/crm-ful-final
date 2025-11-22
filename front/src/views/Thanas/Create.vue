<script setup>
import AppLayout from '@/layouts/AppLayout.vue';

import { useDistrictsStore, useThanasStore } from '@/stores'
import { reactive} from "vue"
import { toast } from 'vue3-toastify'

const districts = useDistrictsStore()
const storeData = useThanasStore()


districts.fetchAll()

const form = reactive({
    name : null,
    district_id : 'Select District'
});

const props = defineProps({
    stats: Array,
    recentTransactions: Array,
    propertyOccupancy: Array,
    recentMaintenanceRequest: Array,
});



const handleSubmit = () => {
    console.log(form);
    
    if(form.name === 'Select District'){
        toast.error('Please Select A District')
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
        <div class="card bg-base-100 shadow-xl overflow-hidden">
            <div class="card-body mx-auto">
                <!-- Post Title -->
                <h1 class="card-title text-3xl mb-2">Add New Thana</h1>
                
                <!-- Meta Information -->
               
                <form @submit.prevent="handleSubmit">
                    <div class="md:w-xl md:flex  gap-2 mt-5">
                        <label class="label md:text-wrap md:w-32">District:</label>
                        <select class="select w-full"   v-model="form.district_id">
                            <option disabled  value="Select District">Select District</option>
                            <option v-for="(v, i) in districts.data" :value="v.id">{{v.name}}</option>
                        </select>
                    </div>
                    <div class="md:w-xl md:flex  gap-2 mt-5">
                        <label class="label md:text-wrap md:w-32">Thana Name: </label>
                        <input type="text" class="input w-full" v-model="form.name">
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