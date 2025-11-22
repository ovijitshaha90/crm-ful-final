<script setup>
import AppLayout from '@/layouts/AppLayout.vue';

import { useGroupsStore } from '@/stores'
import { reactive,watch} from "vue"

const storeData = useGroupsStore()



const form = reactive({
    name : null,
    permissions : 0,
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
                <h1 class="card-title text-3xl mb-2">Create a New Group</h1>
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