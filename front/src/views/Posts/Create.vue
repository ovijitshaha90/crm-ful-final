<script setup>
import AppLayout from '@/layouts/AppLayout.vue';

import { useCategoryStore, usePostsStore } from '@/stores'
import {ref, reactive, watch} from "vue"


const category = useCategoryStore()
const post = usePostsStore()
category.fetchCategories()


const cat = ['badge-info', 'badge-success', 'badge-warning']

const quillOptions = {
    debug: '',
    modules: {
        toolbar: ['bold', 'italic', 'underline']
    },
    placeholder: 'Compose an epic...',
    readOnly: true,
    theme: 'snow'
}

watch(() => category, (newCategory) => {
    if(newCategory.category.length > 0 ){
        form.cat = newCategory.category[0].id
    }
    
}, {
    deep: true
});

const form = reactive({
    title : null,
    content : null,
    cat : null
});

const props = defineProps({
    stats: Array,
    recentTransactions: Array,
    propertyOccupancy: Array,
    recentMaintenanceRequest: Array,
});

const showSource = ref(false);

const handleSubmit = () => {
    // console.log(form);
    post.addPost(form);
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
            <div class="card-body">
                <!-- Post Title -->
                <h1 class="card-title text-3xl mb-2">Title</h1>
                
                <!-- Meta Information -->
               

                <form @submit.prevent="handleSubmit">
                    <div>
                        <label class="label">Title</label>
                        <input type="text" class="input w-full" v-model="form.title">
                    </div>

                    <div >
                       <div>
                         <label class="label">Description</label>
                         <!-- <button type="button" @click="showSource = !showSource" class="btn btn-sm">View HTML</button> -->
                       </div>
                       <template v-if="showSource">
                            <div>
                                {{ safeHtml }}
                            </div>
                       </template>
                       <template v-else>
                            <QuillEditor 
                                contentType="text"
                                theme="snow"
                                :toolbar="[
              ['bold', 'italic', 'underline', 'strike'],
              ['blockquote', 'code-block'],
              ['link', 'image'],
              [{ align: [] }],
              [{ size: ['small', false, 'large', 'huge'] }],
              [{ list: 'ordered' }, { list: 'bullet' }, { list: 'check' }],
              [{ script: 'sub' }, { script: 'super' }],
              [{ direction: 'rtl' }],
              [{ header: [1, 2, 3, 4, 5, 6, false] }],
            ]"
                                class="h-[500px]"
                               style="min-height: 200px;"
                               v-model:content="form.content"
                            />
                       </template>
                    </div>
                    <div class="mt-5">
                        <label class="label">Select Category </label>
                        <select   class="input w-full" v-model="form.cat" >
                            <option  v-for="(v, i) in category.category" :key="i" :value="v.id">{{v.name}}</option>
                        </select>
                    </div>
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