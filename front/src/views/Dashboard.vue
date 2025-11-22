<script setup>
import AppLayout from '@/layouts/AppLayout.vue';

import { useCategoryStore } from '@/stores'
import { Pointer } from 'lucide-vue-next';


const category = useCategoryStore()

category.fetchCategories()

const props = defineProps({
    stats: Array,
    recentTransactions: Array,
    propertyOccupancy: Array,
    recentMaintenanceRequest: Array,
});
</script>

<template>
    <AppLayout>
    <div class="space-y-6">
        <!-- Page Header -->
        <div class="flex items-center justify-between">
            <div>
                <h1 class="text:xl font-bold lg:text-3xl">Index Page</h1>
                <!-- <p class="mt-1 text-base-content/70">Overview of your rent management system</p> -->
            </div>
        </div>

        <!-- Key Statistics -->
        <div class="grid grid-cols-1 gap-6 md:grid-cols-2 lg:grid-cols-4">
            <div v-for="(stat, index) in stats" :key="index" class="stats shadow">
                <div class="stat">
                    <div class="stat-figure text-2xl">{{ stat.icon }}</div>
                    <div class="stat-title text-lg">{{ stat.title }}</div>
                    <div class="stat-value text-primary">{{ stat.value }}</div>
                    <!-- <div class="stat-desc">{{ stat.desc }}</div> -->
                </div>
            </div>
        </div>

        <!-- Main Content Grid -->
        <div class="grid grid-cols-1 gap-6 lg:grid-cols-1">
            <!-- Recent Transactions -->
            <div class="card bg-base-100 shadow-xl lg:col-span-2">
                <div class="card-body">
                    <!-- <h2 class="card-title">Recent Transactions</h2> -->
                    <div class="grid grid-cols-4 gap-4">
                        <div v-for="(v, i) in category.category" :key="i" >
                            <a :href="`resources?category_id=${v.id}`" class="flex items-center gap-2">
                            <div><Pointer class="rotate-90 w-4 h-4" /></div>
                                {{v.name}}
                            </a>
                        </div>
                    </div>
                </div>
            </div>

        </div>

    </div>
    </AppLayout>
</template>