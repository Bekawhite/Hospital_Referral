import streamlit as st
import pandas as pd
import plotly.express as px
from database import Database
from services.analytics_service import AnalyticsService
from utils.pdf_export import PDFExporter
from datetime import datetime, timedelta

class ReportsUI:
    def __init__(self, db, analytics):
        self.db = db
        self.analytics = analytics
        self.pdf_exporter = PDFExporter()
    
    def display(self):
        st.title("📈 Reports & Analytics")
        
        tab1, tab2, tab3, tab4 = st.tabs(["Performance Metrics", "Hospital Analytics", "Ambulance Reports", "Export Data"])
        
        with tab1:
            self.performance_metrics()
        
        with tab2:
            self.hospital_analytics()
        
        with tab3:
            self.ambulance_reports()
        
        with tab4:
            self.export_data()
    
    def performance_metrics(self):
        st.subheader("Performance Metrics")
        
        # Date range selector
        col1, col2 = st.columns(2)
        with col1:
            start_date = st.date_input("Start Date", datetime.now() - timedelta(days=30))
        with col2:
            end_date = st.date_input("End Date", datetime.now())
        
        # KPI cards
        kpis = self.analytics.get_kpis()
        
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Total Referrals", kpis['total_referrals'])
        with col2:
            st.metric("Completion Rate", kpis['completion_rate'])
        with col3:
            st.metric("Avg Response Time", kpis['avg_response_time'])
        with col4:
            st.metric("Active Transfers", kpis['active_referrals'])
        
        # Response time trends
        st.subheader("Response Time Trends")
        
        # Simulated response time data
        dates = pd.date_range(start=start_date, end=end_date, freq='D')
        response_times = [15 + i % 5 for i in range(len(dates))]  # Simulated data
        
        response_df = pd.DataFrame({
            'Date': dates,
            'Response Time (min)': response_times
        })
        
        fig = px.line(response_df, x='Date', y='Response Time (min)', 
                     title="Average Response Time Trend")
        st.plotly_chart(fig, use_container_width=True)
        
        # Referral reasons
        st.subheader("Referral Reasons")
        patients = self.db.get_all_patients()
        
        if patients:
            conditions = [p.condition for p in patients]
            condition_counts = pd.Series(conditions).value_counts()
            
            fig = px.pie(values=condition_counts.values, names=condition_counts.index,
                        title="Referral Reasons Distribution")
            st.plotly_chart(fig, use_container_width=True)
    
    def hospital_analytics(self):
        st.subheader("Hospital Performance")
        
        hospitals_stats = self.analytics.get_hospital_stats()
        
        if not hospitals_stats.empty:
            # Referrals by hospital
            hospital_referrals = hospitals_stats.groupby('hospital')['count'].sum().reset_index()
            
            fig = px.bar(hospital_referrals, x='hospital', y='count',
                        title="Total Referrals by Hospital")
            st.plotly_chart(fig, use_container_width=True)
            
            # Status distribution by hospital
            fig = px.sunburst(hospitals_stats, path=['hospital', 'status'], values='count',
                             title="Referral Status by Hospital")
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No hospital data available")
    
    def ambulance_reports(self):
        st.subheader("Ambulance Utilization")
        
        ambulances = self.db.get_all_ambulances()
        
        if ambulances:
            # Ambulance status distribution
            status_counts = {}
            for ambulance in ambulances:
                status_counts[ambulance.status] = status_counts.get(ambulance.status, 0) + 1
            
            fig = px.pie(values=list(status_counts.values()), names=list(status_counts.keys()),
                        title="Ambulance Status Distribution")
            st.plotly_chart(fig, use_container_width=True)
            
            # Ambulance utilization table
            st.subheader("Ambulance Utilization Details")
            ambulance_data = []
            for ambulance in ambulances:
                utilization = "High" if ambulance.status != 'Available' else "Low"
                ambulance_data.append({
                    'Ambulance ID': ambulance.ambulance_id,
                    'Driver': ambulance.driver_name,
                    'Status': ambulance.status,
                    'Utilization': utilization,
                    'Current Patient': ambulance.current_patient or 'None',
                    'Location': ambulance.current_location
                })
            
            st.dataframe(pd.DataFrame(ambulance_data), use_container_width=True)
        else:
            st.info("No ambulance data available")
    
    def export_data(self):
        st.subheader("Data Export")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.download_button(
                label="📊 Export Referrals as CSV",
                data=self.export_referrals_csv(),
                file_name=f"referrals_{datetime.now().strftime('%Y%m%d')}.csv",
                mime="text/csv"
            )
            
            st.download_button(
                label="🚑 Export Ambulance Data as CSV",
                data=self.export_ambulances_csv(),
                file_name=f"ambulances_{datetime.now().strftime('%Y%m%d')}.csv",
                mime="text/csv"
            )
        
        with col2:
            if st.button("📄 Generate PDF Report"):
                st.info("PDF report generation feature would be implemented here")
            
            if st.button("📈 Export Analytics"):
                st.info("Analytics export feature would be implemented here")
    
    def export_referrals_csv(self):
        patients = self.db.get_all_patients()
        data = []
        for patient in patients:
            data.append({
                'Patient ID': patient.patient_id,
                'Name': patient.name,
                'Age': patient.age,
                'Condition': patient.condition,
                'Referring Hospital': patient.referring_hospital,
                'Receiving Hospital': patient.receiving_hospital,
                'Status': patient.status,
                'Referral Time': patient.referral_time,
                'Assigned Ambulance': patient.assigned_ambulance
            })
        
        df = pd.DataFrame(data)
        return df.to_csv(index=False)
    
    def export_ambulances_csv(self):
        ambulances = self.db.get_all_ambulances()
        data = []
        for ambulance in ambulances:
            data.append({
                'Ambulance ID': ambulance.ambulance_id,
                'Driver': ambulance.driver_name,
                'Contact': ambulance.driver_contact,
                'Status': ambulance.status,
                'Location': ambulance.current_location,
                'Current Patient': ambulance.current_patient
            })
        
        df = pd.DataFrame(data)
        return df.to_csv(index=False)