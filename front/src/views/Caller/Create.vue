<script setup>
import AppLayout from '@/layouts/AppLayout.vue';

import { useDistrictsStore, useThanasStore, useReferralsStore, useCallerStore, useCampsStore } from '@/stores'
import { reactive,watch} from "vue"
import { toast } from 'vue3-toastify'
import moment from "moment"

const timestamp = moment().format("DDMMYYmmss")

const districts = useDistrictsStore()
const thanas = useThanasStore()
const camp = useCampsStore()
const storeData = useCallerStore()
const refreal = useReferralsStore()

refreal.fetchAll()
districts.fetchAll()
thanas.fetchAll()
camp.fetchAll()

const form = reactive({
    caller_id : timestamp,
    telephone : '',
    name : '',
    age : null,
    called_helpline_before : 'New',
    nationality : "National",
    district : '',
    thana: '',
    camp : '',
    sex : '',
    medication : "No",
    medication_details: '',
    therapeutics_service : "No",
    therapeutics_service_details:'',
    problem_description: '',
    symptom: '',
    action_taken: '',
    risk_assessment:'',
    risk_assessment_o:'No',
    issue_of_counseling:'',
    reffred_service:'',
    reason_for_reffred:'',
    service_center_name:'',
    service_center_address:'',
    call_duration:'',
    marital_status:'',
    counseling_service_rating:'',
    how_did_you_hear:'',
    call_types:'',
});

const optionData = reactive({
    districts:null,
    thana: null,
    camp: null,
})

const props = defineProps({
    stats: Array,
    recentTransactions: Array,
    propertyOccupancy: Array,
    recentMaintenanceRequest: Array,
});


watch(
  () => form.district,
  (data) => {
    optionData.thana = thanas.data.filter(t => t.district_name == data)
    optionData.camp = camp.data.filter(t => t.district_name == data)
  },
//   { immediate: true, deep: true }
)
watch (
    ()  => form.service_center_name,
    (data) => {
        const fileName = refreal.data.filter(t=>  t.name == data)
        console.log(fileName[0].name);
        
        form.service_center_address = `Name: ${fileName[0].name}\nAddress: ${fileName[0].address}`
        
    }
)
watch(() => districts.data, (data) => {
    optionData.districts = data
})
watch(() => form.nationality,
    (data) => {
        if(data === "National"){
            optionData.districts = districts.data
        } else {
            const dt  = []
            districts.data.map((t) => { 
                if(t.name === "Cox's Bazar" || t.name === "Noakhali"){
                    dt.push(t)
                }
            })
            optionData.districts = dt
        }
    }
)
const handleSubmit = () => {
    if(form.name === 'Select District'){
        toast.error('Please Select A District')
        return false
    }
    if(form.name === 'Select Thana'){
        toast.error('Please Select A Thana')
        return false
    }
    storeData.addItem(form);
}
</script>
<template>
    <AppLayout>
    <div class="space-y-6">
        <!-- Page Header -->
        <div class="max-w-4xl mx-auto">
        <!-- <h1 class="text-3xl font-bold text-center mb-8 text-gray-800">{{posts.posts.title}}</h1> -->
        <!-- Blog Post Card -->
        <div class="card bg-base-100 shadow-xl overflow-hidden">
            <div class="card-body mx-auto">
                <!-- Post Title -->
                <h1 class="card-title text-3xl mb-2">Caller Information</h1>
                <!-- Meta Information -->
                <form @submit.prevent="handleSubmit">
                    <div class="md:w-xl md:flex  gap-2 mt-5" >
                        <label class="label md:w-32">Unique ID: </label>
                        <input  type="text" disabled class="input w-full"  v-model="form.caller_id">
                    </div>
                    <div class="md:w-xl md:flex gap-2 mt-5">
                        <label class="label md:text-wrap md:w-32">Telephone Number/Caller ID : </label>
                        <input type="text" class="input w-full" v-model="form.telephone">
                    </div>
                    <div class="md:w-xl md:flex gap-2 mt-5">
                        <label class="label md:text-wrap md:w-32">Name (optional) : </label>
                        <input type="text" class="input w-full" v-model="form.name">
                    </div>
                    <div class="md:w-xl md:flex gap-2 mt-5">
                        <label class="label md:w-32">Age : </label>
                        <input type="number" class="input w-full" v-model="form.age">
                    </div>
                    <div class="md:w-xl md:flex gap-2  mt-5 ">
                        <label class="label md:w-32">Caller type:</label>
                        <select class="select w-full"   v-model="form.called_helpline_before">
                            <option value="New">New</option>
                            <option value="Recuring ">Recuring </option>
                            <option value="Unknown">Unknown</option>
                        </select>
                    </div>
                    <div class="md:w-xl md:flex gap-2 mt-5 ">
                        <label class="label md:text-wrap md:w-32">Nationality :</label>
                        <select class="select w-full"   v-model="form.nationality">
                            <option value="National">National</option>
                            <option value="Rohinga">Rohinga</option>
                        </select>
                    </div>
                    <div class="md:w-xl md:flex gap-2  mt-5">
                        <label class="label md:text-wrap md:w-32">Locality :</label>
                        <select class="select w-full"   v-model="form.district">
                            <option disabled  value="">Select District</option>
                            <option v-for="(v, i) in optionData.districts" :value="v.name">{{v.name}}</option>
                        </select>
                    </div>
                    <div class="md:w-xl md:flex gap-2  mt-5" v-if="form.nationality === 'National'">
                        <label class="label md:text-wrap md:w-32">Thana:</label>
                        <select class="select w-full"   v-model="form.thana" >
                            <option disabled  value="">Select Thana</option>
                            <option v-for="(v, i) in optionData.thana" :value="v.name">{{v.name}}</option>
                        </select>
                    </div>
                    <div class="md:w-xl md:flex gap-2 mt-5" v-else>
                        <label class="label md:text-wrap md:w-32">Camp:</label>
                        <select class="select w-full"   v-model="form.camp" >
                            <option disabled  value="">Select Camp</option>
                            <option v-for="(v, i) in optionData.camp" :value="v.name">{{v.name}}</option>
                        </select>
                    </div>
                    <div class="md:w-xl md:flex gap-2 mt-5" >
                        <label class="label md:text-wrap md:w-32">Sex:</label>
                        <select class="select w-full"   v-model="form.sex" >
                            <option value="">Select Sex</option>
                            <option value="Male">Male</option>
                            <option value="Female">Female</option>
                            <option value="Other">Other</option>
                        </select>
                    </div>
                    <div class="md:w-xl md:flex gap-2 mt-5" >
                        <label class="label md:text-wrap md:w-32 ">Are you on any medication?:</label>
                        <select class="select w-full"   v-model="form.medication" >
                            <option value="No">No</option> 
                            <option value="Yes">Yes</option>
                            <option value="Not Asked">Not Asked</option>
                            <option value="Refused to answer">Refused to answer</option>
                        </select>
                    </div>
                    <div class="md:w-xl md:flex gap-2 mt-5" v-if="form.medication === 'Yes'" >
                        <label class="label md:text-wrap md:w-32 ">Specify Medication Description:</label>
                        <textarea class="textarea w-full" placeholder="Specify Medication Description" v-model="form.medication_details"></textarea>
                    </div>
                    <div class="md:w-xl md:flex gap-2 mt-5" >
                        <label class="label md:text-wrap md:w-32 ">Any therapeutic service taken before?:</label>
                        <select class="select w-full"   v-model="form.therapeutics_service" >
                            <option value="No">No</option> 
                            <option value="Yes">Yes</option>
                            <option value="Not Asked">Not Asked</option>
                            <option value="Refused to answer">Refused to answer</option>
                        </select>
                    </div>
                    <div class="md:w-xl md:flex gap-2 mt-5" v-if="form.therapeutics_service === 'Yes'" >
                        <label class="label md:text-wrap md:w-32 ">Specify Therapeutic Service:</label>
                        <textarea class="textarea  w-full" placeholder="Specify Medication Description" v-model="form.therapeutics_service_details"></textarea>
                    </div>

                    <div class="md:w-xl md:flex gap-2 mt-5">
                        <label class="label md:text-wrap md:w-32 ">Description of the problem:</label>
                        <textarea class="textarea  w-full" placeholder="Problem description" v-model="form.problem_description"></textarea>
                    </div>
                    
                    <div class="md:w-xl md:flex gap-2 mt-5">
                        <label class="label md:text-wrap md:w-32">Symptom:</label>
                        <textarea class="textarea w-full" placeholder="Symptom" v-model="form.symptom"></textarea>
                    </div>

                    <div class="md:w-xl md:flex gap-2 mt-5">
                        <label class="label md:text-wrap md:w-32">Action Taken:</label>
                        <textarea class="textarea w-full" placeholder="Action Taken" v-model="form.action_taken"></textarea>
                    </div>
                    
                    <div class="md:w-xl md:flex gap-2 mt-5" >
                        <div class="md:w-32">
                            <label class="label md:text-wrap ">Risk assessment:</label>
                        </div>
                        <div class=" w-full">
                            <select class="select  w-full"   v-model="form.risk_assessment_o" >
                            <option value="Yes">Yes</option>
                            <option value="No">No</option>
                        </select>
                        <textarea class="textarea w-full" placeholder="Service center addres" v-model="form.risk_assessment" v-if="form.risk_assessment_o === 'Yes'"></textarea>
                        </div>                    
                    </div>
                    
                    <div class="md:w-xl md:flex gap-2   mt-5" >
                        <label class="label md:w-32 text-wrap">Issue of counseling:</label>
                        <select class="select w-full"   v-model="form.issue_of_counseling" >
                            <option value="">Select</option>
                            <option value="SRH">SRH</option>
                            <option value="GBV">GBV</option>
                            <option value="MH">MH</option>
                                <option value="GPH">GPH</option>
                                <option value="FP">FP</option>
                            <option value="Other">Other</option>   
                        </select>
                    </div>
                    <div class="md:w-xl md:flex gap-2  mt-5" >
                        <label class="label md:text-wrap md:w-32">What services have been referred to:</label>
                        <select class="select w-full"   v-model="form.reffred_service" >
                            <option value="">Select</option>
                            <option value="SRH">SRH</option>
                            <option value="GBV">GBV</option>
                            <option value="MH">MH</option>
                            <option value="GPH">GPH</option>
                            <option value="FP">FP</option>
                            <option value="Other">Other</option> 
                        </select>
                    </div>

                    <div class="md:w-xl md:flex gap-2  mt-5">
                        <label class="label md:text-wrap md:w-32">Reason for referral:</label>
                        <textarea class="textarea w-full" placeholder="Problem description" v-model="form.reason_for_reffred"></textarea>
                    </div>

                    <div class="md:w-xl md:flex gap-2  mt-5">
                        <label class="label md:text-wrap md:w-32">Service Center Name :</label>
                        <select class="select w-full"   v-model="form.service_center_name">
                            <option disabled  value="">Select service center</option>
                            <option v-for="(v, i) in refreal.data" :value="v.name">{{v.name}}</option>
                        </select>
                    </div>

                    <div class="md:w-xl md:flex gap-2  mt-5">
                        <label class="label md:text-wrap md:w-32">Service Center Address:</label>
                        <textarea class="textarea w-full" placeholder="Service center addres" v-model="form.service_center_address"></textarea>
                    </div>



                    <div class="md:w-xl md:flex gap-2  mt-5" >
                        <label class="label md:text-wrap md:w-32">Call Duration:</label>
                        <select class="select w-full"   v-model="form.call_duration" >
                            <option value="">Select</option>
                            <option value="0-5 minutes">0-5 minutes</option>
                    <option value="6-10 minutes">6-10 minutes</option>
                    <option value="11-15 minutes">11-15 minutes</option>
                    <option value="16-20 minutes">16-20 minutes</option>
                    <option value="21-25 minutes">21-25 minutes</option>
                    <option value="26-30 minutes">26-30 minutes</option>
                    <option value="30-45 minutes">30-45 minutes</option>
                    <option value="Above 45 minutes">Above 45 minutes</option>
                        </select>
                    </div>
                    <div class="md:w-xl md:flex gap-2  mt-5" >
                        <label class="label md:text-wrap md:w-32">Marital Status:</label>
                        <select class="select w-full"   v-model="form.marital_status" >
                            <option value="">Select</option>
                            <option value="Unmarried">Unmarried</option>
                    <option value="Marrieds">Married</option>
                    <option value="Not Asked">Not Asked</option>
                    <option value="Refused to answer">Refused to answer</option>
                        </select>
                    </div>

                    <div class="md:w-xl md:flex gap-2  mt-5" >
                        <label class="label md:text-wrap md:w-32">Caller’s feelings about counseling service:</label>
                        <select class="select w-full"   v-model="form.counseling_service_rating" >
                            <option value="">Select</option>
                            <option value="Satisfactory">Satisfactory</option>
                    <option value="Moderately satisfactory">Moderately satisfactory</option>
                    <option value="Not satisfactory">Not satisfactory</option>
                    <option value="Confusing">Confusing</option>
                    <option value="Not asked">Not Asked</option>
                        </select>
                    </div>

                    <div class="md:w-xl md:flex gap-2  mt-5" >
                        <label class="label md:text-wrap md:w-32">How did you hear about this Helpline:</label>
                        <select class="select w-full"   v-model="form.how_did_you_hear" >
                            <option value="">Select</option>
                             <option value="Radio Program">Radio Program</option>
                    <option value="School">School</option>
                    <option value="Madrasa">Madrasa</option>
                    <option value="Club member">Club member</option>
                    <option value="Gender promoter">Gender promoter</option>
                    <option value="Newspaper">Newspaper</option>
                    <option value="GB project event">GB project event</option>
                    <option value="Friend">Friend</option>
                    <option value="Project staff">Project staff</option>
                    <option value="Parents">Parents</option>
                    <option value="Website">Website</option>
                    <option value="Not asked">Not Asked</option>
                    <option value="Refused to answer">Refused to answer</option>
                        </select>
                    </div>

                    <div class="md:w-xl md:flex gap-2 mt-5" >
                        <label class="label md:text-wrap md:w-32">Call Types:</label>
                        <select class="select w-full"   v-model="form.call_types" >
                            <option value="">Select</option>
                             <option value="complete/dealing">Complete/Running Call</option>
                    <option value="incomplete">Incomplete</option>
                    <option value="hang_up">Hang up call</option>
                    <option value="prank">Prank call</option>
                        </select>
                    </div>

                    
                    <div class="mt-5">
                        <button type="submit"  class="btn btn-accent w-full text-white">Submit</button>
                    </div>
                </form>
            </div>
        </div>
        
    </div>
    </div>
    </AppLayout>
</template>