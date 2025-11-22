import { defineStore } from 'pinia';
import { reactive } from 'vue';

export const useMyToastsStore = defineStore('mytoasts', () => {
    const toasts = reactive({
        type: null,
        message: null,
    });

    const removeMessage = () => {
        toasts.type = null
        toasts.message = null
    }

    return { toasts, removeMessage};
});