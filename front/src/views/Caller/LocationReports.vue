<script setup>
import AppLayout from '@/layouts/AppLayout.vue';

import {  useDistrictsStore,  useCallerStore} from '@/stores'

import { reactive, computed, watch} from 'vue'
import { toast } from 'vue3-toastify'
import moment from 'moment';

const storeData = useCallerStore()

const districts = useDistrictsStore()

districts.fetchAll()




const paginate = reactive({
    total : null,
    current: null,
})
const form = reactive({
    nationality:'National',
    month:null,
    district:null,
})


const report = async (id) => {
    if (form.month === null) {
        toast.error('Select Month');
        return
    }
    if (form.district === null) {
        toast.error('Select District');
        return
    }
    
    await storeData.fetchAll(1,{nationality:form.nationality, month:form.month, district: form.district})    // refresh list

}

const summary = computed(() => {
  const males = storeData.data?.items?.filter(c => c.sex === 'Male')
  const females = storeData.data?.items?.filter(c => c.sex === 'Female')

  return {
    male_10_14: males?.filter(c => c.age_category === '10-14').length,
    male_15_19: males?.filter(c => c.age_category === '15-19').length,
    male_total: males?.length,
    female_10_14: females?.filter(c => c.age_category === '10-14').length,
    female_15_19: females?.filter(c => c.age_category === '15-19').length,
    female_total: females?.length,
    both_10_14: storeData.data?.items?.filter(c => c.age_category === '10-14').length,
    both_15_19: storeData.data?.items?.filter(c => c.age_category === '15-19').length,
    total: storeData.data?.items?.length
  }
})


const downloadReport  = async() => {
    await storeData.downloadsummaryCSV({nationality:form.nationality, month:form.month, district: form.district}) 
}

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
                         <div class="w-24" >
                        <label class="label ">Nationality</label>
                        <select class="select" v-model="form.nationality" >
                            <option value="National">National</option>
                            <option value="Rohinga">Rohinga</option>
                        </select>
                    </div>
                         
                   <div class="w-36">
                        <label class="label">Select Month</label>
                        <input type="month" class="input" v-model="form.month" >
                    </div>
                   <div class="w-32">
                        <label class="label">Select Distric</label>
                        <select class="select" v-model="form.district">
                            <option value="null">Select District</option>
                            <option v-for="(v, i) in districts?.data" :value="v.name" :key="i">{{ v.name }}</option>
                        </select>
                    </div>
                   <div>
                        <button class="btn btn-accent text-white" @click="report">Generate report</button>
                       
                    </div>
                    <div>
                         <button class="btn btn-accent text-white" @click="downloadReport" v-if="storeData.data?.items?.length ">Download report</button>
                    </div>
                    {{ form.month }}
                     </div>
                     <div v-if="form.district">
                         <h2 class="text-2xl text-center mt-5">{{form.district}} - {{ moment(form.month).format("MMMM YYYY") }}</h2>
                     <p class="text-center">Total Call: {{summary?.total}}</p>
                     <div class="overflow-x-auto">
                        <table class="table table-zebra ">
                            <tbody>
                                <tr>
                                    <th rowspan="2">Sex</th>
                                    <th colspan="4" class="text-center">Age</th>
                                    <th rowspan="2" class="text-center">Total</th>
                                    
                                </tr>
                                <tr>
                                    <td>10-14</td>
                                    <td>15-19</td>
                                    <td>20-24</td>
                                    <td>25+</td>
                                </tr>
                                <tr>
                                    <td>Male</td>
                                    <td>{{summary?.male_10_14}}</td>
                                    <td>{{ summary?.male_15_19 }}</td>
                                    <td>0</td>
                                    <td>0</td>
                                    <td>{{summary?.male_total}}</td>
                                </tr>
                                <tr>
                                    <td>Female</td>
                                    <td>{{summary?.female_10_14}}</td>
                                    <td>{{summary?.female_15_19}}</td>
                                    <td>0</td>
                                    <td>0</td>
                                    <td>{{summary?.female_total}}</td>
                                </tr>
                                <tr>
                                    <td>Total</td>
                                    <td>{{summary?.both_10_14}}</td>
                                    <td>{{summary?.both_15_19}}</td>
                                    <td>0</td>
                                    <td>0</td>
                                    <td>{{summary?.total}}</td>
                                </tr>
                            </tbody>
                        </table>
                       
                     </div>
                     </div>
                    
                        
                       
                </div>
            </div>

        </div>

    </div>
    </AppLayout>
</template>