import streamlit as st
from database import Database
from services.notification_service import NotificationService
from services.referral_service import ReferralService
import pandas as pd

class ReferralUI:
    def __init__(self, db, notification_service):
        self.db = db
        self.notification_service = notification_service
        self.referral_service = ReferralService(db)
    
    def display(self):
        st.title("📋 Patient Referral Management")
        
        tab1, tab2, tab3 = st.tabs(["Create Referral", "Active Referrals", "Referral History"])
        
        with tab1:
            self.create_referral_form()
        
        with tab2:
            self.display_active_referrals()
        
        with tab3:
            self.display_referral_history()
    
    def create_referral_form(self):
        st.subheader("Create New Patient Referral")
        
        with st.form("referral_form"):
            col1, col2 = st.columns(2)
            
            with col1:
                name = st.text_input("Patient Name*")
                age = st.number_input("Age*", min_value=0, max_value=120, value=30)
                condition = st.text_input("Medical Condition*")
                referring_physician = st.text_input("Referring Physician*")
            
            with col2:
                referring_hospital = st.selectbox("Referring Hospital*", 
                    ["Jaramogi Oginga Odinga Teaching & Referral Hospital (JOOTRH)",
                     "Kisumu County Referral Hospital",
                     "Lumumba Sub-County Hospital"])
                
                receiving_hospital = st.selectbox("Receiving Hospital*", 
                    ["Jaramogi Oginga Odinga Teaching & Referral Hospital (JOOTRH)",
                     "Kisumu County Referral Hospital",
                     "Lumumba Sub-County Hospital"])
                
                receiving_physician = st.text_input("Receiving Physician")
            
            notes = st.text_area("Clinical Notes")
            
            # Medical Information
            with st.expander("Additional Medical Information"):
                medical_history = st.text_area("Medical History")
                current_medications = st.text_area("Current Medications")
                allergies = st.text_area("Allergies")
            
            # Ambulance Assignment
            available_ambulances = self.db.get_available_ambulances()
            ambulance_options = ["Auto-assign"] + [f"{amb.ambulance_id} - {amb.driver_name}" 
                                                 for amb in available_ambulances]
            
            ambulance_choice = st.selectbox("Ambulance Assignment", ambulance_options)
            
            if st.form_submit_button("Create Referral"):
                if not all([name, age, condition, referring_physician, referring_hospital, receiving_hospital]):
                    st.error("Please fill in all required fields (*)")
                else:
                    patient_data = {
                        'name': name,
                        'age': age,
                        'condition': condition,
                        'referring_hospital': referring_hospital,
                        'receiving_hospital': receiving_hospital,
                        'referring_physician': referring_physician,
                        'receiving_physician': receiving_physician,
                        'notes': notes,
                        'medical_history': medical_history,
                        'current_medications': current_medications,
                        'allergies': allergies,
                        'status': 'Referred'
                    }
                    
                    if ambulance_choice != "Auto-assign":
                        ambulance_id = ambulance_choice.split(" - ")[0]
                        patient_data['assigned_ambulance'] = ambulance_id
                    
                    patient = self.referral_service.create_referral(
                        patient_data, st.session_state.user
                    )
                    
                    if patient:
                        st.success(f"Referral created successfully! Patient ID: {patient.patient_id}")
                        
                        # Send notification
                        self.notification_service.send_notification(
                            receiving_hospital,
                            f"New patient referral: {name} - {condition}",
                            'referral'
                        )
    
    def display_active_referrals(self):
        st.subheader("Active Referrals")
        patients = self.db.get_all_patients()
        active_patients = [p for p in patients if p.status not in ['Arrived at Destination', 'Completed']]
        
        if active_patients:
            data = []
            for patient in active_patients:
                data.append({
                    'Patient ID': patient.patient_id,
                    'Name': patient.name,
                    'Condition': patient.condition,
                    'From': patient.referring_hospital,
                    'To': patient.receiving_hospital,
                    'Status': patient.status,
                    'Ambulance': patient.assigned_ambulance or 'Not assigned'
                })
            
            df = pd.DataFrame(data)
            st.dataframe(df, use_container_width=True)
            
            # Action buttons for each referral
            for patient in active_patients:
                with st.expander(f"Actions for {patient.name}"):
                    self.display_patient_actions(patient)
        else:
            st.info("No active referrals")
    
    def display_patient_actions(self, patient):
        col1, col2, col3 = st.columns(3)
        
        with col1:
            if st.button(f"Assign Ambulance", key=f"assign_{patient.patient_id}"):
                st.session_state[f'assign_ambulance_{patient.patient_id}'] = True
            
            if st.session_state.get(f'assign_ambulance_{patient.patient_id}'):
                available_ambulances = self.db.get_available_ambulances()
                if available_ambulances:
                    ambulance_options = [f"{amb.ambulance_id} - {amb.driver_name}" 
                                       for amb in available_ambulances]
                    selected_ambulance = st.selectbox("Select Ambulance", ambulance_options, 
                                                     key=f"amb_select_{patient.patient_id}")
                    if st.button("Confirm Assignment", key=f"confirm_{patient.patient_id}"):
                        ambulance_id = selected_ambulance.split(" - ")[0]
                        if self.referral_service.assign_ambulance(patient.patient_id, ambulance_id):
                            st.success("Ambulance assigned successfully!")
                            st.session_state[f'assign_ambulance_{patient.patient_id}'] = False
                            st.rerun()
                else:
                    st.warning("No available ambulances")
        
        with col2:
            if st.button("Update Status", key=f"status_{patient.patient_id}"):
                st.session_state[f'update_status_{patient.patient_id}'] = True
            
            if st.session_state.get(f'update_status_{patient.patient_id}'):
                new_status = st.selectbox("New Status", 
                    ["Referred", "Ambulance Dispatched", "Patient Picked Up", 
                     "Transporting to Destination", "Arrived at Destination"],
                    key=f"status_select_{patient.patient_id}")
                if st.button("Update", key=f"update_{patient.patient_id}"):
                    patient.status = new_status
                    self.db.session.commit()
                    st.success("Status updated!")
                    st.session_state[f'update_status_{patient.patient_id}'] = False
                    st.rerun()
        
        with col3:
            if st.button("View Details", key=f"details_{patient.patient_id}"):
                st.session_state[f'view_details_{patient.patient_id}'] = True
            
            if st.session_state.get(f'view_details_{patient.patient_id}'):
                st.write(f"**Medical History:** {patient.medical_history}")
                st.write(f"**Medications:** {patient.current_medications}")
                st.write(f"**Allergies:** {patient.allergies}")
                if st.button("Close", key=f"close_{patient.patient_id}"):
                    st.session_state[f'view_details_{patient.patient_id}'] = False
                    st.rerun()
    
    def display_referral_history(self):
        st.subheader("Referral History")
        patients = self.db.get_all_patients()
        
        if patients:
            data = []
            for patient in patients:
                data.append({
                    'Patient ID': patient.patient_id,
                    'Name': patient.name,
                    'Condition': patient.condition,
                    'From': patient.referring_hospital,
                    'To': patient.receiving_hospital,
                    'Status': patient.status,
                    'Referral Time': patient.referral_time.strftime('%Y-%m-%d %H:%M'),
                    'Ambulance': patient.assigned_ambulance or 'Not assigned'
                })
            
            df = pd.DataFrame(data)
            st.dataframe(df, use_container_width=True)
        else:
            st.info("No referral history")