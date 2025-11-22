<script setup>
import AppLayout from '@/layouts/AppLayout.vue';

import { usePostsStore } from '@/stores'
import { Pointer } from 'lucide-vue-next';
import { useRoute } from 'vue-router';
import { computed } from 'vue'
import moment from 'moment'


const route = useRoute();
const postId = route.params.slug
const posts = usePostsStore()
posts.fetchSinglePost(postId)

// Sanitize before rendering
const safeHtml = computed(() => decodeHtmlEntities(posts.posts.post?.content || ''))

function decodeHtmlEntities(encodedStr) {
  const txt = document.createElement('textarea')
  txt.innerHTML = encodedStr
  return txt.value
}

const cat = ['badge-info', 'badge-success', 'badge-warning']



const props = defineProps({
    stats: Array,
    recentTransactions: Array,
    propertyOccupancy: Array,
    recentMaintenanceRequest: Array,
});
const handleDelete = () => {
    // console.log(form);
    posts.deletePost(postId);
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
                <h1 class="card-title text-3xl mb-2">{{posts.posts.post?.title}}</h1>
                
                <!-- Meta Information -->
                <div class="flex items-center text-sm text-gray-500 mb-4">
                    <div class="flex items-center mr-4">
                        <i class="fas fa-user-circle mr-2"></i>
                        <span> {{posts.posts.author?.first_name}} {{posts.posts.author?.last_name}} </span>
                    </div>
                    <div class="flex items-center mr-4">
                        <i class="far fa-calendar-alt mr-2"></i>
                        <span>{{ moment(posts.posts.created_at).format('MMMM Do YYYY') }}</span>
                    </div>
                    <div class="flex items-center">
                        <i class="fas fa-tag mr-2"></i>
                        <span >{{ posts.posts.post?.tags }}</span>
                    </div>
                </div>

                <!-- Additional Categories -->
                <div class="flex flex-wrap gap-2 mb-5" v-for="(v,i) in posts.posts.category">
                    <span class="badge badge-outline badge-info" :class="cat[Math.floor(Math.random() * cat.length)]" :key="i">{{v.name}}</span>
                    <!-- <span class="badge badge-outline badge-success">AI</span>
                    <span class="badge badge-outline badge-warning">Frontend</span> -->
                </div>
                
                <!-- Post Content -->

                <!-- <div>
                    {{ posts.posts }}
                </div>
                <hr> -->
                <div class="prose max-w-none mb-6" v-html="safeHtml" >
                </div>
                
                <!-- Action Buttons -->
                <div class="card-actions justify-end mt-6">
                    <RouterLink :to="`/blog/${posts.posts.post?.id}/edit`" class="btn btn-outline btn-info">
                        <i class="fas fa-edit mr-2"></i> Edit Post
                    </RouterLink>
                    <button class="btn btn-outline btn-error" @click="handleDelete">
                        <i class="fas fa-trash-alt mr-2"></i> Delete Post
                    </button>
                </div>
            </div>
        </div>
        
    </div>
    </div>
    </AppLayout>
</template>