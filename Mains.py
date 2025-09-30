from models import hospitals_df, ambulances_df
import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime
import sys
import os

# Add the app directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from auth import Authentication
from database import Database
from services.analytics_service import AnalyticsService
from services.notification_service import NotificationService
from ui.dashboard import DashboardUI
from ui.referral import ReferralUI
from ui.tracking import TrackingUI
from ui.handover import HandoverUI
from ui.communication import CommunicationUI
from ui.reports import ReportsUI
from ui.driver_ui import DriverUI

# Page configuration
st.set_page_config(
    page_title="Kisumu County Hospital Referral System",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

class HospitalReferralApp:
    def __init__(self):
        self.auth = Authentication()
        self.db = Database()
        self.analytics = AnalyticsService(self.db)
        self.notifications = NotificationService()
        
        # Initialize UI components
        self.dashboard_ui = DashboardUI(self.db, self.analytics)
        self.referral_ui = ReferralUI(self.db, self.notifications)
        self.tracking_ui = TrackingUI(self.db)
        self.handover_ui = HandoverUI(self.db)
        self.communication_ui = CommunicationUI(self.db, self.notifications)
        self.reports_ui = ReportsUI(self.db, self.analytics)
        self.driver_ui = DriverUI(self.db, self.notifications)
        
        # Initialize session state
        if 'authenticated' not in st.session_state:
            st.session_state.authenticated = False
        if 'user' not in st.session_state:
            st.session_state.user = None
        if 'simulation_running' not in st.session_state:
            st.session_state.simulation_running = False
    
    def run(self):
        # Sidebar authentication
        self.auth.setup_auth_ui()
        
        # Main application
        if st.session_state.get('authenticated'):
            self.render_main_app()
        else:
            self.render_login_page()
    
    def render_login_page(self):
        """Render login page when not authenticated"""
        st.title("🏥 Kisumu County Hospital Referral System")
        st.markdown("""
        ## Welcome to the Hospital Referral & Ambulance Tracking System
        
        Please login using the sidebar to access the system.
        
        **Demo Credentials:**
        - Admin: `admin` / `admin123`
        - Hospital Staff: `hospital_staff` / `staff123`
        - Ambulance Driver: `driver` / `driver123`
        """)
        
        # System overview (public view)
        st.subheader("System Overview")
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Hospitals in Network", "40")
        with col2:
            st.metric("Ambulances", "20")
        with col3:
            st.metric("Coverage Area", "Kisumu County")
    
    def render_main_app(self):
        """Render main application based on user role"""
        user_role = st.session_state.user['role']
        
        # Role-based navigation
        if user_role == 'Admin':
            self.render_admin_interface()
        elif user_role == 'Hospital Staff':
            self.render_staff_interface()
        elif user_role == 'Ambulance Driver':
            self.render_driver_interface()
        
        # Footer
        st.markdown("---")
        st.markdown(
            "**Kisumu County Hospital Referral System** | "
            "Secure • Reliable • Efficient"
        )
    
    def render_admin_interface(self):
        """Admin interface with all features"""
        st.sidebar.title("Admin Navigation")
        
        tabs = st.tabs([
            "📊 Dashboard", 
            "📋 Referrals", 
            "🚑 Tracking", 
            "📄 Handovers",
            "💬 Communication", 
            "📈 Reports",
            "👥 User Management"
        ])
        
        with tabs[0]:
            self.dashboard_ui.display()
        with tabs[1]:
            self.referral_ui.display()
        with tabs[2]:
            self.tracking_ui.display()
        with tabs[3]:
            self.handover_ui.display()
        with tabs[4]:
            self.communication_ui.display()
        with tabs[5]:
            self.reports_ui.display()
        with tabs[6]:
            self.render_user_management()
    
    def render_staff_interface(self):
        """Hospital staff interface"""
        st.sidebar.title("Staff Navigation")
        
        tabs = st.tabs([
            "📊 Dashboard", 
            "📋 Create Referral", 
            "🚑 Tracking", 
            "📄 Handovers",
            "💬 Communication"
        ])
        
        with tabs[0]:
            self.dashboard_ui.display()
        with tabs[1]:
            self.referral_ui.display()
        with tabs[2]:
            self.tracking_ui.display()
        with tabs[3]:
            self.handover_ui.display()
        with tabs[4]:
            self.communication_ui.display()
    
    def render_driver_interface(self):
        """Driver interface - mobile optimized"""
        self.driver_ui.display_driver_dashboard()
    
    def render_user_management(self):
        """User management (admin only)"""
        if self.auth.require_auth(['Admin']):
            st.header("👥 User Management")
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("Add New User")
                with st.form("add_user_form"):
                    username = st.text_input("Username")
                    password = st.text_input("Password", type="password")
                    email = st.text_input("Email")
                    role = st.selectbox("Role", ["Admin", "Hospital Staff", "Ambulance Driver"])
                    hospital = st.selectbox("Hospital", ["All Facilities"])
                    
                    if st.form_submit_button("Add User"):
                        st.success(f"User {username} added successfully")
            
            with col2:
                st.subheader("Current Users")
                users_data = [
                    {"Username": "admin", "Role": "Admin", "Hospital": "All Facilities"},
                    {"Username": "hospital_staff", "Role": "Hospital Staff", "Hospital": "JOOTRH"},
                    {"Username": "driver", "Role": "Ambulance Driver", "Hospital": "Ambulance Service"}
                ]
                st.dataframe(users_data)

if __name__ == "__main__":
    app = HospitalReferralApp()
    app.run()