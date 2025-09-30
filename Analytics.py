import pandas as pd
from datetime import datetime, timedelta
import streamlit as st
from database import Database

class AnalyticsService:
    def __init__(self, db):
        self.db = db
    
    def get_kpis(self):
        patients = self.db.get_all_patients()
        ambulances = self.db.get_all_ambulances()
        
        total_referrals = len(patients)
        active_referrals = len([p for p in patients if p.status not in ['Arrived at Destination', 'Completed']])
        available_ambulances = len([a for a in ambulances if a.status == 'Available'])
        
        # Calculate average response time (simplified)
        response_times = []
        for patient in patients:
            if patient.assigned_ambulance and patient.status == 'Arrived at Destination':
                response_times.append(15)  # minutes
        
        avg_response_time = sum(response_times) / len(response_times) if response_times else 0
        
        return {
            'total_referrals': total_referrals,
            'active_referrals': active_referrals,
            'available_ambulances': available_ambulances,
            'avg_response_time': f"{avg_response_time:.1f} min",
            'completion_rate': f"{(total_referrals - active_referrals) / total_referrals * 100:.1f}%" if total_referrals > 0 else "0%"
        }
    
    def get_referral_trends(self):
        patients = self.db.get_all_patients()
        df = pd.DataFrame([{
            'date': p.referral_time.date(),
            'condition': p.condition,
            'hospital': p.referring_hospital
        } for p in patients])
        
        if not df.empty:
            trends = df.groupby('date').size().reset_index(name='count')
            return trends
        return pd.DataFrame()
    
    def get_hospital_stats(self):
        patients = self.db.get_all_patients()
        df = pd.DataFrame([{
            'hospital': p.referring_hospital,
            'status': p.status
        } for p in patients])
        
        if not df.empty:
            stats = df.groupby(['hospital', 'status']).size().reset_index(name='count')
            return stats
        return pd.DataFrame()