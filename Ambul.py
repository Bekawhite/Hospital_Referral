import streamlit as st
from database import Database
import pandas as pd

class AmbulanceService:
    def __init__(self, db):
        self.db = db
    
    def get_available_ambulances_df(self):
        """Get available ambulances as DataFrame"""
        ambulances = self.db.get_available_ambulances()
        data = []
        for ambulance in ambulances:
            data.append({
                'Ambulance ID': ambulance.ambulance_id,
                'Driver': ambulance.driver_name,
                'Contact': ambulance.driver_contact,
                'Location': ambulance.current_location,
                'Status': ambulance.status
            })
        return pd.DataFrame(data)
    
    def update_ambulance_location(self, ambulance_id, latitude, longitude, location_name):
        """Update ambulance location"""
        try:
            ambulance = self.db.session.query(Ambulance).filter(
                Ambulance.ambulance_id == ambulance_id
            ).first()
            if ambulance:
                ambulance.latitude = latitude
                ambulance.longitude = longitude
                ambulance.current_location = location_name
                self.db.session.commit()
                return True
        except Exception as e:
            st.error(f"Error updating ambulance location: {e}")
        return False