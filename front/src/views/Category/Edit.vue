<script setup>
import AppLayout from '@/layouts/AppLayout.vue';

import { useCategoryStore } from '@/stores'
import { reactive,watch} from "vue"
import { useRoute } from 'vue-router';

const route = useRoute();
const catId = route.params.id

const category = useCategoryStore()

category.fetchSingleCategory(catId)


const cat = ['badge-info', 'badge-success', 'badge-warning']

const form = reactive({
    name : category.category.name,
    description : category.category.description
});

watch(
  () => category.category,
  (newPost) => {
    if (newPost) {
      form.name = newPost?.name || null
      form.description = category.category?.description || null
    }
  },
  { immediate: true, deep: true }
)


const handleSubmit = () => {
    // console.log(form);
    category.updateCategory(catId, form);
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
                <h1 class="card-title text-3xl mb-2">Title</h1>
                
                <!-- Meta Information -->
               

               <form @submit.prevent="handleSubmit">
                    <div class="md:w-xl md:flex  gap-2 mt-5">
                        <label class="label md:text-wrap md:w-32">Name</label>
                        <input type="text" class="input w-full" v-model="form.name">
                    </div>
                    <div class="md:w-xl md:flex  gap-2 mt-5">
                        <label class="label md:text-wrap md:w-32">Description</label>
                        <input type="text" class="input w-full" v-model="form.description">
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