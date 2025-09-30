import streamlit as st
from database import Database
from datetime import datetime

class ReferralService:
    def __init__(self, db):
        self.db = db
    
    def create_referral(self, patient_data, user):
        """Create a new patient referral"""
        try:
            patient_data['created_by'] = user['role']
            patient = self.db.add_patient(patient_data)
            
            # Create referral record
            referral_data = {
                'patient_id': patient.patient_id,
                'ambulance_id': patient_data.get('assigned_ambulance'),
                'created_by': user['role']
            }
            self.db.add_referral(referral_data)
            
            return patient
        except Exception as e:
            st.error(f"Error creating referral: {e}")
            return None
    
    def assign_ambulance(self, patient_id, ambulance_id):
        """Assign ambulance to patient"""
        try:
            patient = self.db.get_patient_by_id(patient_id)
            if patient:
                patient.assigned_ambulance = ambulance_id
                patient.status = 'Ambulance Assigned'
                self.db.session.commit()
                
                # Update ambulance status
                self.db.update_ambulance_status(ambulance_id, 'On Transfer', patient_id)
                return True
        except Exception as e:
            st.error(f"Error assigning ambulance: {e}")
        return False