<script setup>
import AuthLayout from '@/layouts/AuthLayout.vue';
import { LoaderCircle } from 'lucide-vue-next';
import { ref } from 'vue'
import { useAuthStore } from '@/stores/auth'

const authStore = useAuthStore()
const form = ref({
  email: '',
  password: ''
})
const loading = ref(false)
const error = ref(null)

const submit = async () => {
  error.value = null
  loading.value = true
  
  try {
    await authStore.login(form.value)
  } catch (err) {
    error.value = err
  } finally {
    loading.value = false
  }
}
const title = import.meta.env.VITE_API_SITE_TITLE;
const desc = import.meta.env.VITE_API_SITE_DESC;
</script>

<template>
    <AuthLayout :title="title" :description="desc">
    <form @submit.prevent="submit" class="space-y-4">
        <div class="form-control">
            <label class="label">
                <span class="label-text">Email</span>
            </label>
            <input type="email" placeholder="Enter your email" class="input w-full" v-model="form.email" required />
            <!-- <span class="text-error">asds</span> -->
        </div>

        <div class="form-control">
            <label class="label">
                <span class="label-text">Password</span>
            </label>
            <input type="password" placeholder="Enter your password" class="input w-full" required v-model="form.password" />
            <!-- <span class="text-error">sds</span> -->
        </div>

        <!-- <div class="form-control">
            <label class="label cursor-pointer justify-start">
                <input type="checkbox"  class="mr-1 size-4 checkbox-primary accent-primary" />
                <span class="label-text">Remember me</span>
            </label>
        </div> -->

        <div class="form-control mt-6">
            <button type="submit" class="btn w-full btn-primary" >
                <LoaderCircle v-if="loading"  class="h-4 w-4 animate-spin" />
               Login
            </button>
        </div>
    </form>

    <!-- <div  class="divider">OR</div> -->

    <!-- <div class="space-y-2 text-center">
        <a href="#" class="link text-sm link-primary">Forgot password?</a>
        <p class="text-sm">
            Don't have an account?
            <a href="#" class="link link-primary">Sign up</a>
        </p>
    </div> -->
    </AuthLayout>
</template>