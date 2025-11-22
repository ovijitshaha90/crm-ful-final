import { defineStore } from 'pinia'
import { ref } from 'vue'
import api from '@/services/api' 
import { toast } from 'vue3-toastify'
import { useMyToastsStore } from './mytoast'
import { useRouter } from 'vue-router'


export const useCategoryStore = defineStore('category', () => {
  const router = useRouter()
  const category = ref([])
  const loading = ref(false)
  const error = ref(null)
  const ms = useMyToastsStore()

  // Fetch all todos from API
  const fetchCategories = async () => {
    loading.value = true
    error.value = null
    try {
      const response = await api.get('post/category')
      category.value = response.data.data
    } catch (err) {
      error.value = err.response?.data?.data?.detail || 'Failed to fetch category'
      console.error('Error fetching category:', err)
    } finally {
      loading.value = false
    }
  }

  const fetchSingleCategory = async (id) => {
    loading.value = true
    error.value = null
    
    try {
      const response = await api.get('post/category/single/'+id)
      
      category.value = response.data.data
      
    } catch (err) {
      error.value = err.response?.data?.data?.detail || 'Failed to fetch posts'
      console.error('Error fetching posts:', err)
    } finally {
      loading.value = false
    }
  }

  // Add new todo via API
  const addCategory = async (form) => {
    loading.value = true
    try {
      const response = await api.post('/post/category', form)
      ms.toasts.message = 'Category added successfully'
      ms.toasts.type = 'success'
      console.log(response.data?.data);
      router.push('/postcategories')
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

  // update
   const updateCategory = async (id, form) => {
    
    loading.value = true
    try {
      const response = await api.put(`post/category/${id}`, form)
      ms.toasts.message = 'Category updated successfully'
      ms.toasts.type = 'success'
      console.log(response.data.data?.data);
      router.push('/postcategories')
    } catch (err) {
      error.value = err.response?.data?.data?.detail || 'Failed to add post'
      console.error('Error updating category:', error.value)
      for (let index = 0; index < error.value.length; index++) {
        
        toast.error(error.value[index]?.loc[1] +' ' + error.value[index].msg)
        
      }
      throw err
    } finally {
      loading.value = false
    }
  }

  // Delete todo via API
  const deleteCategory = async (id) => {
    loading.value = true
    try {
      await api.delete(`/post/category/delete/${id}`)
      toast.success('Category delete successfully')
    } catch (err) {
      error.value = err.response?.data?.data?.detail || 'Failed to add post'
      console.error('Error adding post:', error.value)
      throw err
    } finally {
      loading.value = false
    }
  }

  return {
    category,
    loading,
    error,
    fetchCategories,
    addCategory,
    fetchSingleCategory,
    updateCategory,
    deleteCategory
  }
})