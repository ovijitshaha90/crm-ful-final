<script setup>
import AppLayout from '@/layouts/AppLayout.vue';

import {  useUsersStore, useAuthStore, useCallerStore} from '@/stores'
import moment from 'moment';
import { reactive, computed, watch} from 'vue'
import { toast } from 'vue3-toastify'

const storeData = useCallerStore()

const user = useAuthStore()

// storeData.fetchAll()


const paginate = reactive({
    total : null,
    current: null,
})
const form = reactive({
    nationality:'National',
    start_date:null,
    end_date:null,
})


// Generate visible pagination buttons
const visiblePages = computed(() => {
  const total = paginate.total
  const current = paginate.current
  const delta = 2
  const range = []
  const rangeWithDots = []

  // middle range
  for (let i = Math.max(2, current - delta); i <= Math.min(total - 1, current + delta); i++) {
    range.push(i)
  }

  // first
  if (current - delta > 2) {
    rangeWithDots.push("...")
  }

  rangeWithDots.unshift(1)
  rangeWithDots.push(...range)

  // last
  if (current + delta < total - 1) {
    rangeWithDots.push("...")
  }
  if (total > 1) {
    rangeWithDots.push(total)
  }

  return rangeWithDots
})

const  goTo = async(p) => {
  if (p === "..." || p < 1 || p > paginate.total) return
  paginate.current = p
  await storeData.fetchAll(p,{nationality:form.nationality, start_date:form.start_date, end_date: form.end_date})
  // 🔹 Call your API here using page.value
}


const report = async (id) => {
    if (form.start_date === null) {
        toast.error('Select Start Date');
        return
    }
    if (form.end_date === null) {
        toast.error('Select End Date');
        return
    }
    
    await storeData.fetchAll(1,{nationality:form.nationality, start_date:form.start_date, end_date: form.end_date})    // refresh list
}

const downloadReport  = async() => {
    await storeData.downloadCSV({nationality:form.nationality, start_date:form.start_date, end_date: form.end_date}) 
}
watch(
  () => storeData.data, 
  (newPost) => {
    if (newPost) {
      paginate.total = newPost?.pages || null
      paginate.current = newPost?.page || null
      
    }
  },
  { immediate: true, deep: true }
)
</script>

<template>
    <AppLayout>
    <div class="space-y-6">
        <!-- Page Header -->
        <div class="flex items-center justify-between">
            <div>
                <h1 class="text:xl font-bold lg:text-3xl">All Caller Data</h1>
                <!-- <p class="mt-1 text-base-content/70">Overview of your rent management system</p> -->
            </div>
        </div>
        <!-- Main Content Grid -->
        <div class="grid grid-cols-1 gap-6 lg:grid-cols-1">
            <!-- Recent Transactions -->
            <div class="card bg-base-100 shadow-xl lg:col-span-2">
                <div class="card-body">
                    <!-- <h2 class="card-title">Recent Transactions</h2> -->
                     <div class="flex gap-2 items-end">
                         <div >
                        <label class="label ">Nationality</label>
                        <select class="select" v-model="form.nationality" >
                            <option value="National">National</option>
                            <option value="Rohinga">Rohinga</option>
                        </select>
                    </div>
                         
                   <div>
                        <label class="label">Start Data</label>
                        <input type="date" class="input" v-model="form.start_date" >
                    </div>
                   <div>
                        <label class="label">End Data</label>
                        <input type="date" class="input"  v-model="form.end_date" >
                    </div>
                   <div>
                        <button class="btn btn-accent text-white" @click="report">Generate report</button>
                       
                    </div>
                    <div>
                         <button class="btn btn-accent text-white" @click="downloadReport" v-if="storeData.data?.items?.length ">Download report</button>
                    </div>
                    
                     </div>
                     
                     <div class="overflow-x-auto">
                        <table class="table table-zebra">
                            <tbody>
                                <tr>
                                    <th>#SL</th>
                                    <th>Caller ID</th>
                                    <th>Telephone</th>
                                    <th>Name</th>
                                    <th>Called Helpline Before</th>

                                    <th>Nationality</th>
                                    <th>Locality</th>
                                    <th>Thana</th>
                                    <th>Camp</th>
                                    <th>Sex</th>

                                    <th>Age</th>
                                    <th>Age Category</th>

                                    <th>Medication</th>
                                    <th>Medication Details</th>

                                    <th>Symptom</th>

                                    <th>Risk Assessment</th>
                                    <th>Issue of Counseling</th>
                                    <th>Call duration</th>
                                </tr>
                                <tr v-for="(v, i) in storeData.data?.items" :key="i">
                                    <td>{{v.id}}</td>
                                <td >{{v.caller_id}}</td>
                                <td >{{v.telephone}}</td>
                                <td >{{v.name}}</td>
                                <td >{{v.called_helpline_before}}</td>
                                <td >{{v.nationality}}</td>
                                <td >{{v.district}}</td>
                                <td >{{v.thana}}</td>
                                <td >{{v.camp}}</td>
                                <td >{{v.sex}}</td>
                                <td >{{v.age}}</td>
                                <td >{{v.age_category}}</td>
                                <td >{{v.medication}}</td>
                                <td >{{v.medication_details}}</td>
                                <td >{{v.symptom}}</td>
                                <td >{{v.risk_assessment}}</td>
                                <td >{{v.issue_of_counseling}}</td>
                                <td >{{v.call_duration}}</td>
                            </tr>
                            </tbody>
                        </table>
                     </div>
                        

                        <div class="flex justify-end mt-5">
                             <div class="join ">
                                <button class="join-item btn"
                                :disabled="paginate.current === 1"
                                @click="goTo(paginate.current - 1)"
                                >«</button>
                                <button class="join-item btn"
                                 v-for="p in visiblePages"
                                :key="p"
                                :class="{ 'btn-active': p === paginate.current }"
                                @click="goTo(p)"
                                >{{p}}</button>
                                <button class="join-item btn"
                                :disabled="paginate.current === paginate.total"
                                @click="goTo(paginate.current + 1)"
                                >»</button>
                            </div>
                        </div>
                       
                </div>
            </div>

        </div>

    </div>
    </AppLayout>
</template>