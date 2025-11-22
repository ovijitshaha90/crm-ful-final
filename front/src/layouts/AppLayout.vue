<script setup>
import {
    Banknote,
    Box,
    ChartBarStacked,
    Gauge,
    Landmark,
    LayoutDashboard,
    Menu,
    Paintbrush,
    Receipt,
    ScrollText,
    User,
    User2,
    X,
} from 'lucide-vue-next';
import { computed, watch, onUpdated } from 'vue';
import Headerbar from '../components/Headerbar.vue';
import SideBar from '../components/SideBar.vue';
import { useMyToastsStore } from '@/stores';
import { toast } from "vue3-toastify";
// import { useToastsStore } from '../stores/toasts';
// const toastsStore = useToastsStore();
// const toasts = computed(() => {
//     return toastsStore.toasts;
// });
const mytoast = useMyToastsStore()
onUpdated(()=> {
    
    if(mytoast.toasts.message && mytoast.toasts.type === 'success'){
        toast.success(mytoast.toasts.message, {
            transition: "zoom",
        });
    }
    if(mytoast.toasts.message && (mytoast.toasts.type === 'error')){
        toast.error(mytoast.toasts.message, {
            transition: "zoom",
        });
    }
    mytoast.removeMessage()
});



const title = import.meta.env.VITE_API_SITE_TITLE;
const desc = import.meta.env.VITE_API_SITE_DESC;
</script>

<template>
    <!-- Toast Container -->
    <!-- <div v-if="toasts.length > 0" class="toast-top toast-end toast z-[9999]">
        <template v-for="(toast, index) in toasts" :key="'toast' + index">
            <div class="alert" :class="{
                'alert-success': toast.type == 'success'
            }">
                <span>{{ toast.message }}</span>
                <button class="btn btn-sm" :class="{
                    'btn-success' : toast.type = 'success'
                }" @click="toastsStore.removeToast(toast.id)">
                    <X class="h-4 w-4" />
                </button>
            </div>
        </template>
    </div> -->

    <div class="drawer lg:drawer-open">
        <input id="my-drawer" type="checkbox" class="drawer-toggle" />

        <SideBar />

        <main class="drawer-content flex flex-col">
            <!-- Navbar -->
            <div class="navbar bg-primary lg:hidden">
                <div class="flex-none">
                    <label for="my-drawer" class="btn btn-square btn-primary">
                        <Menu />
                    </label>
                </div>
                <div class="flex-1">
                    <a href="#" class="btn text-xl btn-primary">{{title}}</a>
                </div>
            </div>

            <!-- Header bar -->
            <Headerbar />

            <!-- Main Content -->
            <div class="w-full p-4">
                <div class="space-y-4">
                    <slot />
                </div>
            </div>
        </main>
    </div>
</template>