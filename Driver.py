import streamlit as st
from database import Database
from services.notification_service import NotificationService
from datetime import datetime

class DriverUI:
    def __init__(self, db, notification_service):
        self.db = db
        self.notification_service = notification_service
    
    def display_driver_dashboard(self):
        st.header("🚑 Ambulance Driver Dashboard")
        
        # Get current driver's ambulance
        driver_name = st.session_state.user.get('name', st.session_state.user['role'])
        ambulance = self.db.session.query(Ambulance).filter(
            Ambulance.driver_name == driver_name
        ).first()
        
        if not ambulance:
            st.error("No ambulance assigned to you")
            return
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Ambulance ID", ambulance.ambulance_id)
        with col2:
            st.metric("Status", ambulance.status)
        with col3:
            st.metric("Location", ambulance.current_location)
        
        # Current mission
        if ambulance.current_patient and ambulance.status == 'On Transfer':
            patient = self.db.get_patient_by_id(ambulance.current_patient)
            st.subheader("Current Mission")
            
            col1, col2 = st.columns(2)
            with col1:
                st.write(f"**Patient:** {patient.name}")
                st.write(f"**Condition:** {patient.condition}")
                st.write(f"**From:** {patient.referring_hospital}")
                st.write(f"**To:** {patient.receiving_hospital}")
            
            with col2:
                if st.button("🚦 Start Trip", use_container_width=True):
                    self.db.update_ambulance_status(ambulance.ambulance_id, 'On Transfer')
                    st.success("Trip started!")
                    st.rerun()
                
                if st.button("📝 Update Vitals", use_container_width=True):
                    self.show_vitals_form(patient)
                
                if st.button("✅ Mark Delivered", use_container_width=True):
                    self.complete_mission(ambulance, patient)
        
        elif ambulance.status == 'Available':
            st.info("Awaiting assignment...")
        
        # Quick vitals update form
        st.subheader("Quick Actions")
        self.quick_actions(ambulance)
    
    def show_vitals_form(self, patient):
        with st.form("vitals_form"):
            st.subheader("Update Patient Vitals")
            
            bp = st.text_input("Blood Pressure", value="120/80")
            heart_rate = st.number_input("Heart Rate (bpm)", min_value=0, max_value=200, value=72)
            spo2 = st.number_input("Oxygen Saturation (%)", min_value=0, max_value=100, value=98)
            notes = st.text_area("Observations")
            
            if st.form_submit_button("Update Vitals"):
                patient.vital_signs = {
                    'blood_pressure': bp,
                    'heart_rate': heart_rate,
                    'oxygen_saturation': spo2,
                    'notes': notes,
                    'timestamp': datetime.utcnow().isoformat()
                }
                self.db.session.commit()
                st.success("Vitals updated!")
    
    def complete_mission(self, ambulance, patient):
        ambulance.status = 'Available'
        ambulance.current_patient = None
        ambulance.mission_complete = True
        patient.status = 'Arrived at Destination'
        
        self.db.session.commit()
        
        self.notification_service.send_notification(
            patient.receiving_hospital,
            f"Patient {patient.name} has arrived via ambulance {ambulance.ambulance_id}",
            'arrival'
        )
        
        st.success("Mission completed! Patient delivered successfully.")
    
    def quick_actions(self, ambulance):
        col1, col2, col3 = st.columns(3)
        
        with col1:
            if st.button("🔄 Mark Available", use_container_width=True):
                ambulance.status = 'Available'
                self.db.session.commit()
                st.success("Status updated to Available")
                st.rerun()
        
        with col2:
            if st.button("⛑️ Mark On Break", use_container_width=True):
                ambulance.status = 'On Break'
                self.db.session.commit()
                st.success("Status updated to On Break")
                st.rerun()
        
        with col3:
            if st.button("🔧 Maintenance", use_container_width=True):
                ambulance.status = 'Maintenance'
                self.db.session.commit()
                st.success("Status updated to Maintenance")
                st.rerun()
        
        # Emergency button
        if st.button("🚨 EMERGENCY ASSISTANCE", use_container_width=True, type="secondary"):
            st.error("EMERGENCY SIGNAL SENT! Help is on the way.")
            self.notification_service.send_notification(
                "Control Center",
                f"EMERGENCY: Ambulance {ambulance.ambulance_id} requires assistance!",
                'emergency'
            )