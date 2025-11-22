<script setup>
defineProps({
    title: String,
    description: String,
});
</script>
<template>
    <div class="flex min-h-screen items-center justify-center bg-base-200">
        <div class="card w-md bg-base-100 shadow-xl">
            <div class="card-body">
                <div class="text-center space-y-1.5 mb-3">
                    <div class="flex justify-center">
                        <RouterLink to="/" ><img class="card bg-base-100 h-24 shadow-sm" src="../assets/logo.png" alt=""></img></RouterLink>
                    </div>
                    <!-- <h2 class="text-2xl font-bold justify-center"></h2> -->
                    <!-- <p class="text-base-content">{{ description }}</p> -->
                    
                </div>

                <slot />
            </div>
        </div>
    </div>
</template>