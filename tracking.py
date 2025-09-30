import streamlit as st
import pydeck as pdk
import pandas as pd
from database import Database
from utils.map_utils import MapUtils

class TrackingUI:
    def __init__(self, db):
        self.db = db
        self.map_utils = MapUtils()
    
    def display(self):
        st.title("🚑 Live Ambulance Tracking")
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            self.display_live_map()
        
        with col2:
            self.display_ambulance_list()
            self.display_patient_tracking()
    
    def display_live_map(self):
        st.subheader("Live Tracking Map")
        
        # Get hospitals and ambulances data
        hospitals_df = self.get_hospitals_data()
        ambulances = self.db.get_all_ambulances()
        
        # Create map
        map_obj = self.map_utils.create_live_map(hospitals_df, ambulances)
        st.pydeck_chart(map_obj)
    
    def display_ambulance_list(self):
        st.subheader("Ambulance Status")
        
        ambulances = self.db.get_all_ambulances()
        
        for ambulance in ambulances:
            status_color = "🟢" if ambulance.status == 'Available' else "🔴"
            
            with st.expander(f"{status_color} {ambulance.ambulance_id} - {ambulance.driver_name}"):
                st.write(f"**Status:** {ambulance.status}")
                st.write(f"**Location:** {ambulance.current_location}")
                st.write(f"**Contact:** {ambulance.driver_contact}")
                
                if ambulance.current_patient:
                    patient = self.db.get_patient_by_id(ambulance.current_patient)
                    if patient:
                        st.write(f"**Current Patient:** {patient.name}")
                        st.write(f"**Destination:** {patient.receiving_hospital}")
    
    def display_patient_tracking(self):
        st.subheader("Patient Transfers")
        
        patients = self.db.get_all_patients()
        active_transfers = [p for p in patients if p.status in 
                          ['Ambulance Dispatched', 'Patient Picked Up', 'Transporting to Destination']]
        
        if active_transfers:
            for patient in active_transfers:
                with st.expander(f"🚑 {patient.name}"):
                    st.write(f"**Condition:** {patient.condition}")
                    st.write(f"**From:** {patient.referring_hospital}")
                    st.write(f"**To:** {patient.receiving_hospital}")
                    st.write(f"**Status:** {patient.status}")
                    st.write(f"**Ambulance:** {patient.assigned_ambulance}")
                    
                    # Progress bar for transfer
                    status_progress = {
                        'Referred': 0,
                        'Ambulance Dispatched': 25,
                        'Patient Picked Up': 50,
                        'Transporting to Destination': 75,
                        'Arrived at Destination': 100
                    }
                    
                    progress = status_progress.get(patient.status, 0)
                    st.progress(progress / 100)
        else:
            st.info("No active patient transfers")
    
    def get_hospitals_data(self):
        """Get hospitals data for mapping"""
        hospitals_data = {
            'facility_name': [
                'Jaramogi Oginga Odinga Teaching & Referral Hospital (JOOTRH)',
                'Kisumu County Referral Hospital',
                'Lumumba Sub-County Hospital',
                'Ahero Sub-County Hospital'
            ],
            'latitude': [-0.0754, -0.0754, -0.1058, -0.1743],
            'longitude': [34.7695, 34.7695, 34.7568, 34.9169],
            'facility_type': ['Referral Hospital', 'Referral Hospital', 'Sub-County Hospital', 'Sub-County Hospital']
        }
        return pd.DataFrame(hospitals_data)