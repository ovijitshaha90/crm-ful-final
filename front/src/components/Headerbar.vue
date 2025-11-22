<script setup>
import { ChevronDown, Crown, LogOut, Settings } from 'lucide-vue-next';


import { useAuthStore } from '@/stores'


const  authStore = useAuthStore()
const user = authStore.user

</script>

<template>
    <div class="flex items-center justify-between border-b border-primary/20 p-4">
        <div class="flex-1 pr-4">
            <!-- <input type="search" class="input max-w-xl" placeholder="Search..."> -->
        </div>

        <!-- User Dropdown -->
        <div class="dropdown dropdown-end">
            <div tabindex="0" role="button" class="btn flex items-center gap-2">
                <div class="flex flex-col items-end">
                    <span class="text-sm sm:inline">{{user.first_name}}</span>
                    <!-- <span class="hidden text-xs capitalize opacity-60 sm:inline"> Plan </span> -->
                </div>
                <ChevronDown class="h-4 w-4" />
            </div>
            <ul tabindex="0" class="dropdown-content menu z-[100] mt-3 w-52 rounded-box bg-primary p-2">
                
                <li>
                    <a href="route('profile.edit')" class="text-base-100">
                        <Settings class="h-4 w-4" />
                        Settings
                    </a>
                </li>

                <!-- Logout -->
                <li>
                    <a href="route('logout')" method="post" as="button" class="text-base-100">
                        <LogOut class="h-4 w-4" />
                        Logout
                    </a>
                </li>
            </ul>
        </div>
    </div>
</template>