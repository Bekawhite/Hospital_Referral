import streamlit as st
import pandas as pd
import plotly.express as px
from database import Database
from services.analytics_service import AnalyticsService

class DashboardUI:
    def __init__(self, db, analytics):
        self.db = db
        self.analytics = analytics
    
    def display(self):
        st.title("📊 Dashboard Overview")
        
        # KPI Metrics
        kpis = self.analytics.get_kpis()
        
        col1, col2, col3, col4, col5 = st.columns(5)
        
        with col1:
            st.metric("Total Referrals", kpis['total_referrals'])
        with col2:
            st.metric("Active Referrals", kpis['active_referrals'])
        with col3:
            st.metric("Available Ambulances", kpis['available_ambulances'])
        with col4:
            st.metric("Avg Response Time", kpis['avg_response_time'])
        with col5:
            st.metric("Completion Rate", kpis['completion_rate'])
        
        # Charts and Data
        col1, col2 = st.columns(2)
        
        with col1:
            self.display_referral_trends()
        
        with col2:
            self.display_ambulance_status()
        
        # Recent referrals
        st.subheader("Recent Referrals")
        self.display_recent_referrals()
    
    def display_referral_trends(self):
        st.subheader("Referral Trends")
        trends = self.analytics.get_referral_trends()
        
        if not trends.empty:
            fig = px.line(trends, x='date', y='count', 
                         title="Daily Referral Trends")
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No referral data available")
    
    def display_ambulance_status(self):
        st.subheader("Ambulance Status")
        ambulances = self.db.get_all_ambulances()
        
        if ambulances:
            status_counts = {}
            for ambulance in ambulances:
                status_counts[ambulance.status] = status_counts.get(ambulance.status, 0) + 1
            
            fig = px.pie(values=list(status_counts.values()), 
                        names=list(status_counts.keys()),
                        title="Ambulance Status Distribution")
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No ambulance data available")
    
    def display_recent_referrals(self):
        patients = self.db.get_all_patients()
        recent_patients = sorted(patients, key=lambda x: x.referral_time, reverse=True)[:5]
        
        if recent_patients:
            data = []
            for patient in recent_patients:
                data.append({
                    'Patient ID': patient.patient_id,
                    'Name': patient.name,
                    'Condition': patient.condition,
                    'From': patient.referring_hospital,
                    'To': patient.receiving_hospital,
                    'Status': patient.status,
                    'Time': patient.referral_time.strftime('%Y-%m-%d %H:%M')
                })
            
            st.dataframe(pd.DataFrame(data), use_container_width=True)
        else:
            st.info("No recent referrals")