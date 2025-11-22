<script setup>
import AppLayout from '@/layouts/AppLayout.vue';

import { useCategoryStore, usePostsStore } from '@/stores'
import { useRoute } from 'vue-router';
import { computed } from 'vue'
import {ref, watch, reactive} from "vue"

const route = useRoute();
const category = useCategoryStore()
category.fetchCategories()
const postId = route.params.slug
const posts = usePostsStore()
posts.fetchSinglePost(postId)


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


const form = reactive({
    title : '',
    content : '',
    cat : null
});

// Sanitize before rendering
const safeHtml = computed(() => decodeHtmlEntities(posts.posts.post?.content || ''))
function decodeHtmlEntities(encodedStr) {
  const txt = document.createElement('textarea')
  txt.innerHTML = encodedStr
  return txt.value
}
watch(
  () => posts.posts,
  (newPost) => {
    if (newPost.post) {
      form.title = newPost.post?.title || null
      form.content = decodeHtmlEntities(posts.posts.post?.content || '')
    }
    if (newPost.category) {
      form.cat = newPost?.category[0].id || null
    }
  },
  { immediate: true, deep: true }
)



const props = defineProps({
    stats: Array,
    recentTransactions: Array,
    propertyOccupancy: Array,
    recentMaintenanceRequest: Array,
});

const showSource = ref(false);

const handleSubmit = () => {
    // console.log(form);
    posts.updatePost(postId, form);
}

</script>
<style >
  .prose ul { margin: 0.6rem 0 !important; padding-left: 1.25rem !important; list-style: disc !important; }
  .prose ul > li { margin: 0.25rem 0; line-height: 1.6; }
</style>
<template>
     <AppLayout>
        <!-- <pre>{{ posts.posts.category[0].id }}</pre> -->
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