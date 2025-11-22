import './assets/main.css'

import { createApp } from 'vue'
import { createPinia } from 'pinia'
import App from './App.vue'
import router from "./router";
import Vue3Toastify from 'vue3-toastify'
import 'vue3-toastify/dist/index.css'
import { QuillEditor } from '@vueup/vue-quill'
import '@vueup/vue-quill/dist/vue-quill.snow.css';

const app = createApp(App)

app.use(createPinia())
app.use(router);
app.use(Vue3Toastify, {
  autoClose: 3000,
  position: 'top-right',
  theme: 'colored',
  hideProgressBar: false,
  closeButton: true,
  pauseOnHover: true,
  transition: 'slide',
})

app.component('QuillEditor', QuillEditor)

app.mount('#app')
