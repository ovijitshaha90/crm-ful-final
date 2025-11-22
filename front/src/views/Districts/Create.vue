<script setup>
import AppLayout from '@/layouts/AppLayout.vue';

import { useDistrictsStore } from '@/stores'
import { reactive} from "vue"
import { toast } from 'vue3-toastify'


const storeData = useDistrictsStore()



const form = reactive({
    name : 'Select Division',
    division : null
});

const props = defineProps({
    stats: Array,
    recentTransactions: Array,
    propertyOccupancy: Array,
    recentMaintenanceRequest: Array,
});



const handleSubmit = () => {
    if(form.name === 'Select Division'){
        toast.error('Please Select A Division')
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
                <h1 class="card-title text-3xl mb-2">Add New District</h1>
                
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