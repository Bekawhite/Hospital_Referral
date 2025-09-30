import streamlit as st
from database import Database
from datetime import datetime

class HandoverUI:
    def __init__(self, db):
        self.db = db
    
    def display(self):
        st.title("📄 Patient Handover Management")
        
        tab1, tab2 = st.tabs(["Create Handover Form", "Handover History"])
        
        with tab1:
            self.create_handover_form()
        
        with tab2:
            self.display_handover_history()
    
    def create_handover_form(self):
        st.subheader("Create Handover Form")
        
        # Get patients who have arrived but don't have handover forms
        patients = self.db.get_all_patients()
        eligible_patients = [p for p in patients if p.status == 'Arrived at Destination']
        
        if not eligible_patients:
            st.info("No patients eligible for handover (must have status 'Arrived at Destination')")
            return
        
        patient_options = {f"{p.patient_id} - {p.name}": p for p in eligible_patients}
        selected_patient_key = st.selectbox("Select Patient", list(patient_options.keys()))
        selected_patient = patient_options[selected_patient_key]
        
        with st.form("handover_form"):
            st.write(f"**Patient:** {selected_patient.name}")
            st.write(f"**Condition:** {selected_patient.condition}")
            st.write(f"**From:** {selected_patient.referring_hospital}")
            st.write(f"**To:** {selected_patient.receiving_hospital}")
            
            st.subheader("Vital Signs at Handover")
            col1, col2 = st.columns(2)
            
            with col1:
                blood_pressure = st.text_input("Blood Pressure", value="120/80")
                heart_rate = st.number_input("Heart Rate (bpm)", min_value=0, max_value=200, value=72)
            
            with col2:
                temperature = st.number_input("Temperature (°C)", min_value=30.0, max_value=45.0, value=36.6)
                oxygen_saturation = st.number_input("Oxygen Saturation (%)", min_value=0, max_value=100, value=98)
            
            st.subheader("Handover Details")
            receiving_physician = st.text_input("Receiving Physician*")
            handover_notes = st.text_area("Handover Notes")
            
            # Additional information
            with st.expander("Additional Information"):
                condition_changes = st.text_area("Condition Changes During Transfer")
                interventions = st.text_area("Interventions During Transfer")
                medications_administered = st.text_area("Medications Administered")
            
            if st.form_submit_button("Complete Handover"):
                if not receiving_physician:
                    st.error("Please enter the receiving physician")
                else:
                    handover_data = {
                        'patient_id': selected_patient.patient_id,
                        'patient_name': selected_patient.name,
                        'age': selected_patient.age,
                        'condition': selected_patient.condition,
                        'referring_hospital': selected_patient.referring_hospital,
                        'receiving_hospital': selected_patient.receiving_hospital,
                        'referring_physician': selected_patient.referring_physician,
                        'receiving_physician': receiving_physician,
                        'vital_signs': {
                            'blood_pressure': blood_pressure,
                            'heart_rate': heart_rate,
                            'temperature': temperature,
                            'oxygen_saturation': oxygen_saturation
                        },
                        'medical_history': selected_patient.medical_history,
                        'current_medications': selected_patient.current_medications,
                        'allergies': selected_patient.allergies,
                        'notes': handover_notes,
                        'ambulance_id': selected_patient.assigned_ambulance,
                        'created_by': st.session_state.user['role']
                    }
                    
                    # Add handover form
                    handover = self.db.add_handover_form(handover_data)
                    
                    # Update patient status
                    selected_patient.status = 'Completed'
                    selected_patient.receiving_physician = receiving_physician
                    self.db.session.commit()
                    
                    st.success("Handover completed successfully!")
                    st.balloons()
    
    def display_handover_history(self):
        st.subheader("Handover History")
        
        handovers = self.db.session.query(HandoverForm).all()
        
        if handovers:
            for handover in handovers:
                with st.expander(f"{handover.patient_name} - {handover.transfer_time.strftime('%Y-%m-%d %H:%M')}"):
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.write(f"**Patient ID:** {handover.patient_id}")
                        st.write(f"**Age:** {handover.age}")
                        st.write(f"**Condition:** {handover.condition}")
                        st.write(f"**Referring Hospital:** {handover.referring_hospital}")
                        st.write(f"**Receiving Hospital:** {handover.receiving_hospital}")
                    
                    with col2:
                        st.write(f"**Referring Physician:** {handover.referring_physician}")
                        st.write(f"**Receiving Physician:** {handover.receiving_physician}")
                        st.write(f"**Ambulance:** {handover.ambulance_id}")
                        st.write(f"**Handover Time:** {handover.transfer_time.strftime('%Y-%m-%d %H:%M')}")
                    
                    # Vital signs
                    if handover.vital_signs:
                        st.subheader("Vital Signs at Handover")
                        vitals = handover.vital_signs
                        col1, col2, col3, col4 = st.columns(4)
                        with col1:
                            st.metric("BP", vitals.get('blood_pressure', 'N/A'))
                        with col2:
                            st.metric("HR", f"{vitals.get('heart_rate', 'N/A')} bpm")
                        with col3:
                            st.metric("Temp", f"{vitals.get('temperature', 'N/A')}°C")
                        with col4:
                            st.metric("SpO2", f"{vitals.get('oxygen_saturation', 'N/A')}%")
                    
                    # Notes
                    if handover.notes:
                        st.write(f"**Handover Notes:** {handover.notes}")
        else:
            st.info("No handover forms completed")