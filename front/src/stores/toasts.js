import { defineStore } from 'pinia';
import { ref } from 'vue';

export const useToastsStore = defineStore('toasts', () => {
    const toasts = ref([]);

    const addToast = (toast) => {
        const id = toasts.value.length + 1
        toast.id = id
        toasts.value.push(toast);
        setTimeout(() => {
            // toasts.value = toasts.value.filter(ts )
            // toasts.value.remove(toasts.value.length + 1)
            toasts.value = toasts.value.filter((toast) => toast.id != id);
        }, 5000);
        return toast
    };

    const removeToast = (id) => {
        toasts.value = toasts.value.filter((toast) => toast.id != id);
    };

    return { toasts, addToast, removeToast };
});