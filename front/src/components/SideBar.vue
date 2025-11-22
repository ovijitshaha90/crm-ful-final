<script setup>
import { ChevronRight, LayoutDashboard, BadgePlus, SquarePen, SquareMousePointer, Menu, Logs, BookMarked, LogOut } from 'lucide-vue-next';
import { computed, onMounted, ref } from 'vue';

import { useAuthStore } from '@/stores/auth'  // Adjusted path
import { useRouter } from 'vue-router'

const title = import.meta.env.VITE_API_SITE_TITLE;
const desc = import.meta.env.VITE_API_SITE_DESC;

const authStore = useAuthStore()
const router = useRouter()

const handleLogout = () => {
  authStore.logout()
  router.push('/login')
}




const openMenus = ref([]);


const isActive = (pathName) => {
    return false
};

// Automatically expand submenus if one of them is active
onMounted(() => {
    
});

const toggleMenu = (index) => {
    if (openMenus.value.includes(index)) {
        openMenus.value = openMenus.value.filter((i) => i !== index);
    } else {
        openMenus.value.push(index);
    }
};
</script>

<template>
    <aside class="drawer-side ">
        <label for="my-drawer" class="drawer-overlay"></label>
        <div class="menu min-h-full w-72 bg-blue-950 p-4 text-sm  ">
            <!-- Header -->
            <div class="mb-4 px-3">
                <RouterLink to="/"><img class="card bg-base-100 h-24 shadow-sm" src="../assets/logo.png" alt=""></img></RouterLink>
                <!-- <h1 class="text-xl font-bold text-base-100"></h1> -->
                <!-- <p class="text-sm text-base-100 opacity-70">{{desc}}</p> -->
            </div>

            <!-- Menu Links -->
            <ul class="space-y-1">
                <li>
                    <RouterLink
                        to="/"
                        class="flex items-center gap-2 rounded px-4 py-2 text-base-100 bg-primary-content text-neutral"
                        prefetch="hover"
                        cache-for="5000">
                        <LayoutDashboard />
                        Dashboard
                    </RouterLink>
                </li>
                <li>
                    <RouterLink
                        to="/resources"
                        class="flex items-center gap-2 rounded px-4 py-2 text-base-100 "
                        prefetch="hover"
                        cache-for="5000">
                        <BadgePlus />
                        Resources
                    </RouterLink>
                </li>
                <li>
                    <RouterLink
                        to="/callerinfos/create"
                        class="flex items-center gap-2 rounded px-4 py-2 text-base-100 "
                        prefetch="hover"
                        cache-for="5000">
                        <SquarePen />
                        Add Caller Information
                    </RouterLink>
                </li>
                <li>
                    <button class="flex w-full items-center justify-between rounded px-4 py-2 text-base-100 transition" @click.stop="toggleMenu(1)">
                        <span class="flex items-center gap-2">
                            <SquareMousePointer />
                            Resource Management
                        </span>
                        <ChevronRight class="h-4 w-4 transform transition-transform" :class="{ 'rotate-90': openMenus.includes(1) }" />
                    </button>
                    <ul v-show="openMenus.includes(1)" class="mt-1 space-y-1 pl-2">
                        <li>
                            <RouterLink to="/postcategories/create" class="flex items-center gap-2 rounded px-3 py-1 text-base-100" prefetch="hover" cache-for="5000"
                                    >
                                    <ChevronRight class="h-4 w-4 transform transition-transform" />
                                    Add New Category
                                </RouterLink>
                        </li>
                        <li>
                            <RouterLink to="/postcategories" class="flex items-center gap-2 rounded px-3 py-1 text-base-100" prefetch="hover" cache-for="5000"
                                    >
                                    <ChevronRight class="h-4 w-4 transform transition-transform" />
                                    Show All Category
                                </RouterLink>
                        </li>
                        <li>
                            <RouterLink to="/blog/create" class="flex items-center gap-2 rounded px-3 py-1 text-base-100" prefetch="hover" cache-for="5000"
                                    >
                                    <ChevronRight class="h-4 w-4 transform transition-transform" />
                                    Add New Resource
                                </RouterLink>
                        </li>
                        <li>
                            <RouterLink to="/resources" class="flex items-center gap-2 rounded px-3 py-1 text-base-100" prefetch="hover" cache-for="5000"
                                    >
                                    <ChevronRight class="h-4 w-4 transform transition-transform" />
                                    Show All Resource
                                </RouterLink>
                        </li>
                    </ul>
                </li>
                <li>
                    <button class="flex w-full items-center justify-between rounded px-4 py-2 text-base-100 transition" @click.stop="toggleMenu(2)">
                        <span class="flex items-center gap-2">
                            <Menu />
                            Area Managment
                        </span>
                        <ChevronRight class="h-4 w-4 transform transition-transform" :class="{ 'rotate-90': openMenus.includes(2) }" />
                    </button>
                    <ul v-show="openMenus.includes(2)" class="mt-1 space-y-1 pl-2">
                        <li>
                            <RouterLink to="/districts" class="flex items-center gap-2 rounded px-3 py-1 text-base-100" prefetch="hover" cache-for="5000"
                                    >
                                    <ChevronRight class="h-4 w-4 transform transition-transform" />
                                    Districts
                                </RouterLink>
                        </li>
                        <li>
                            <RouterLink to="/thanas" class="flex items-center gap-2 rounded px-3 py-1 text-base-100" prefetch="hover" cache-for="5000"
                                    >
                                    <ChevronRight class="h-4 w-4 transform transition-transform" />
                                    Thana
                                </RouterLink>
                        </li>
                        <li>
                            <RouterLink to="/camps" class="flex items-center gap-2 rounded px-3 py-1 text-base-100" prefetch="hover" cache-for="5000"
                                    >
                                    <ChevronRight class="h-4 w-4 transform transition-transform" />
                                    Camps
                                </RouterLink>
                        </li>
                    </ul>
                </li>
                <li>
                    <button class="flex w-full items-center justify-between rounded px-4 py-2 text-base-100 transition" @click.stop="toggleMenu(3)">
                        <span class="flex items-center gap-2">
                            <BadgePlus />
                            Referal Management
                        </span>
                        <ChevronRight class="h-4 w-4 transform transition-transform" :class="{ 'rotate-90': openMenus.includes(3) }" />
                    </button>
                    <ul v-show="openMenus.includes(3)" class="mt-1 space-y-1 pl-2">
                        <li>
                            <RouterLink to="/referrals/create" class="flex items-center gap-2 rounded px-3 py-1 text-base-100" prefetch="hover" cache-for="5000"
                                    >
                                    <ChevronRight class="h-4 w-4 transform transition-transform" />
                                    Add new refereal center
                                </RouterLink>
                        </li>
                        <li>
                            <RouterLink to="/referrals" class="flex items-center gap-2 rounded px-3 py-1 text-base-100" prefetch="hover" cache-for="5000"
                                    >
                                    <ChevronRight class="h-4 w-4 transform transition-transform" />
                                    Show all refereal center
                                </RouterLink>
                        </li>
                    </ul>
                </li>
                <li>
                    <button class="flex w-full items-center justify-between rounded px-4 py-2 text-base-100 transition" @click.stop="toggleMenu(4)">
                        <span class="flex items-center gap-2">
                            <Logs />
                            Administrations
                        </span>
                        <ChevronRight class="h-4 w-4 transform transition-transform" :class="{ 'rotate-90': openMenus.includes(4) }" />
                    </button>
                    <ul v-show="openMenus.includes(4)" class="mt-1 space-y-1 pl-2">
                        <li>
                            <RouterLink to="/admin/users" class="flex items-center gap-2 rounded px-3 py-1 text-base-100" prefetch="hover" cache-for="5000"
                                    >
                                    <ChevronRight class="h-4 w-4 transform transition-transform" />
                                    Users Management
                                </RouterLink>
                        </li>
                        <li>
                            <RouterLink to="/admin/groups" class="flex items-center gap-2 rounded px-3 py-1 text-base-100" prefetch="hover" cache-for="5000"
                                    >
                                    <ChevronRight class="h-4 w-4 transform transition-transform" />
                                    Groups Management
                                </RouterLink>
                        </li>
                    </ul>
                </li>
                <li>
                    <button class="flex w-full items-center justify-between rounded px-4 py-2 text-base-100 transition" @click.stop="toggleMenu(5)">
                        <span class="flex items-center gap-2">
                            <BookMarked />
                            Reports
                        </span>
                        <ChevronRight class="h-4 w-4 transform transition-transform" :class="{ 'rotate-90': openMenus.includes(5) }" />
                    </button>
                    <ul v-show="openMenus.includes(5)" class="mt-1 space-y-1 pl-2">
                        <li>
                            <RouterLink to="/callerinfos" class="flex items-center gap-2 rounded px-3 py-1 text-base-100" prefetch="hover" cache-for="5000"
                                    >
                                    <ChevronRight class="h-4 w-4 transform transition-transform" />
                                    Show All Caller Info
                                </RouterLink>
                        </li>
                        <li>
                            <RouterLink to="/reports" class="flex items-center gap-2 rounded px-3 py-1 text-base-100" prefetch="hover" cache-for="5000"
                                    >
                                    <ChevronRight class="h-4 w-4 transform transition-transform" />
                                    Show Reports
                                </RouterLink>
                        </li>
                        <li>
                            <RouterLink to="/location_reports" class="flex items-center gap-2 rounded px-3 py-1 text-base-100" prefetch="hover" cache-for="5000"
                                    >
                                    <ChevronRight class="h-4 w-4 transform transition-transform" />
                                    Location Reports
                                </RouterLink>
                        </li>
                       <!--  <li>
                            <RouterLink to="#" class="flex items-center gap-2 rounded px-3 py-1 text-base-100" prefetch="hover" cache-for="5000"
                                    >
                                    <ChevronRight class="h-4 w-4 transform transition-transform" />
                                    Dowload Full Reports
                                </RouterLink>
                        </li> -->
                    </ul>
                </li>
                <li>
                    <RouterLink
                        to="#"
                        @click="handleLogout" 
                        class="flex items-center gap-2 rounded px-4 py-2 text-base-100 "
                        prefetch="hover"
                        cache-for="5000">
                        <LogOut />
                        Logout
                    </RouterLink>
                </li>
            </ul>
        </div>
    </aside>
</template>