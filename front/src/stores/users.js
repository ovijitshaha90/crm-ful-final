import { defineStore } from 'pinia'
import { ref } from 'vue'
import api from '@/services/api' 
import { toast } from 'vue3-toastify'
import { useMyToastsStore } from './mytoast'
import { useRouter } from 'vue-router'


export const useUsersStore = defineStore('users', () => {
  const router = useRouter()
  const data = ref([])
  const group = ref([])
  const loading = ref(false)
  const error = ref(null)
  const ms = useMyToastsStore()
  const apiUrl = 'users'
  const messageText = 'Users'
  const localUrl = '/admin/users'

  // Fetch all todos from API
  const fetchAll = async (pageNumber = 1, options = {}) => {
    loading.value = true
    error.value = null
    data.value = null
    
    try {
      const response = await api.get(apiUrl, {
        params: {
          page: pageNumber,
          ...options,
        }
      })
      data.value = response.data?.data
    } catch (err) {
      
      error.value = err.response?.data?.data?.detail || 'Failed to fetch '+messageText
      console.error(`Error fetching ${messageText}:`, err)
    } finally {
      loading.value = false
    }
  }

  const fetchSingle = async (id) => {
    loading.value = true
    error.value = null
    
    try {
      const response = await api.get(apiUrl+'/single/'+id)
      
      data.value = response.data?.data
      
    } catch (err) {
      error.value = err.response?.data?.data?.detail || 'Failed to fetch '+messageText
      console.error(`Error fetching ${messageText}:`, err)
    } finally {
      loading.value = false
    }
  }

  const useGroup = async(id) => {
    loading.value = true
    error.value = null
    
    try {
      const response = await api.get(apiUrl+'/group/'+id)
      
      group.value = response.data.data
      
    } catch (err) {
      error.value = err.response?.data?.data?.detail || 'Failed to fetch '+messageText
      console.error(`Error fetching ${messageText}:`, err)
    } finally {
      loading.value = false
    }
  }

  // Add new todo via API
  const addItem = async (form) => {
    loading.value = true
    try {
      const response = await api.post(apiUrl, form)
      ms.toasts.message = messageText+' added successfully'
      ms.toasts.type = 'success'
      
      router.push(localUrl)
    } catch (err) {
      error.value = err.response?.data?.data?.detail || 'Failed to add post'
      console.error(`Error adding ${messageText}:`, error.value)
      for (let index = 0; index < error.value.length; index++) {
        
        toast.error(error.value[index]?.loc[1] +' ' + error.value[index].msg)
        
      }
      throw err
    } finally {
      loading.value = false
    }
  }

  // update
   const updateItem = async (id, form) => {
    
    loading.value = true
    try {
      const response = await api.put(`${apiUrl}/${id}`, form)
      ms.toasts.message = messageText+' updated successfully'
      ms.toasts.type = 'success'
      console.log(response.data.data?.data);
      router.push(localUrl)
    } catch (err) {
      error.value = err.response?.data?.data?.detail || 'Failed to add '+messageText
      console.error(`Error updating ${messageText}:`, error.value)
      for (let index = 0; index < error.value.length; index++) {
        
        toast.error(error.value[index]?.loc[1] +' ' + error.value[index].msg)
        
      }
      throw err
    } finally {
      loading.value = false
    }
  }

  // Delete todo via API
  const deleteItem = async (id, type) => {
    loading.value = true
    try {
      await api.delete(`${apiUrl}/${id}/${type}`)
      toast.success(messageText+' '+type+'  successfully')
    } catch (err) {
      error.value = err.response?.data?.data?.detail || 'Failed to add '+messageText
      console.error(`Error adding ${messageText}:`, error.value)
      throw err
    } finally {
      loading.value = false
    }
  }

  return {
    data,
    group,
    loading,
    error,
    fetchAll,
    fetchSingle,
    useGroup,
    addItem,
    updateItem,
    deleteItem
  }
})