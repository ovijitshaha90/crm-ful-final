import { defineStore } from 'pinia'
import { ref } from 'vue'
import api from '@/services/api' 
import { toast } from 'vue3-toastify'
import { useRouter } from 'vue-router'
import { useMyToastsStore } from './mytoast'


export const usePostsStore = defineStore('posts', () => {
  const router = useRouter()
  const posts = ref([])
  const loading = ref(false)
  const error = ref(null)
  const ms = useMyToastsStore()

  // Fetch all todos from API
  const fetchPosts = async (pageNumber = 1, options = {}) => {
    loading.value = true
    error.value = null
    try {
      const response = await api.get('post', {
        params: {
          page: pageNumber,
          ...options,
        }
      })
      posts.value = response.data.data
    } catch (err) {
      error.value = err.response?.data?.data?.detail || 'Failed to fetch posts'
      console.error('Error fetching posts:', err)
    } finally {
      loading.value = false
    }
  }

  const fetchSinglePost = async (slug) => {
    loading.value = true
    error.value = null
    
    try {
      const response = await api.get('post/single/'+slug)
      posts.value = response.data.data
      
    } catch (err) {
      error.value = err.response?.data?.data?.detail || 'Failed to fetch posts'
      console.error('Error fetching posts:', err)
    } finally {
      loading.value = false
    }
  }

  // Add new todo via API
  const addPost = async (form) => {
    loading.value = true
    
    try {
      const response = await api.post('/post', form)
      ms.toasts.message = 'Post added successfully'
      ms.toasts.type = 'success'
      console.log(response.data.data?.data);
      router.push('/resources')
    } catch (err) {
      error.value = err.response?.data?.data?.detail || 'Failed to add post'
      console.error('Error adding post:', error.value)
      for (let index = 0; index < error.value.length; index++) {
        
        toast.error(error.value[index]?.loc[1] +' ' + error.value[index].msg)
        
      }
      throw err
    } finally {
      loading.value = false
    }
  }

  // Toggle todo completion status via API
  const updatePost = async (id, form) => {
    
    loading.value = true
    try {
      const response = await api.put(`/post/edit/${id}`, form)
      ms.toasts.message = 'Post updated successfully'
      ms.toasts.type = 'success'
      console.log(response.data.data?.data);
      router.push('/resources')
    } catch (err) {
      error.value = err.response?.data?.data?.detail || 'Failed to add post'
      console.error('Error adding post:', error.value)
      for (let index = 0; index < error.value.length; index++) {
        
        toast.error(error.value[index]?.loc[1] +' ' + error.value[index].msg)
        
      }
      throw err
    } finally {
      loading.value = false
    }
  }

  // Delete posy via API
  const deletePost = async (id) => {
    loading.value = true
    try {
      await api.delete(`/post/delete/${id}`)
      ms.toasts.message = 'Post delete successfully'
      ms.toasts.type = 'success'
      router.push('/resources')
    } catch (err) {
      error.value = err.response?.data?.data?.detail || 'Failed to add post'
      // console.error('Error adding post:', error.value)
      throw err
    } finally {
      loading.value = false
    }
  }

  return {
    posts,
    loading,
    error,
    fetchPosts,
    fetchSinglePost,
    addPost,
    updatePost,
    deletePost
    // toggleComplete,
    // deleteTodo
  }
})