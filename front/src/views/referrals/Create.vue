<script setup>
import AppLayout from '@/layouts/AppLayout.vue';

import { useDistrictsStore, useThanasStore, useReferralsStore } from '@/stores'
import { reactive,watch} from "vue"
import { toast } from 'vue3-toastify'

const districts = useDistrictsStore()
const thanas = useThanasStore()
const storeData = useReferralsStore()


districts.fetchAll()
thanas.fetchAll()

const form = reactive({
    name : null,
    address : null,
    district_id : 'Select District',
    thana_id : 'Select Thana',
    thana: []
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
        <div class="card bg-base-100 shadow-xl overflow-hidden">
            <div class="card-body mx-auto">
                <!-- Post Title -->
                <h1 class="card-title text-3xl mb-2">Create Referral</h1>
                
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
                        <select class="select w-full"   v-model="form.district_id">
                            <option disabled  value="Select District">Select District</option>
                            <option v-for="(v, i) in districts.data" :value="v.id">{{v.name}}</option>
                        </select>
                    </div>
                    <div class="md:w-xl md:flex  gap-2 mt-5">
                        <label class="label md:text-wrap md:w-32">Thana:</label>
                        <select class="select w-full"   v-model="form.thana_id" onchange="">
                            <option disabled  value="Select Thana">Select Thana</option>
                            <option v-for="(v, i) in form.thana" :value="v.id">{{v.name}}</option>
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