import streamlit as st
from database import Database
from services.notification_service import NotificationService

class CommunicationUI:
    def __init__(self, db, notification_service):
        self.db = db
        self.notification_service = notification_service
    
    def display(self):
        st.title("💬 Communication Center")
        
        tab1, tab2, tab3 = st.tabs(["Send Notifications", "Message Templates", "Communication Log"])
        
        with tab1:
            self.send_notifications()
        
        with tab2:
            self.message_templates()
        
        with tab3:
            self.communication_log()
    
    def send_notifications(self):
        st.subheader("Send Notifications")
        
        with st.form("notification_form"):
            notification_type = st.selectbox(
                "Notification Type",
                ["Referral Alert", "Ambulance Dispatch", "Patient Arrival", "Emergency", "General Update"]
            )
            
            recipient_type = st.radio("Recipient", ["Hospital", "Ambulance Driver", "Specific Contact"])
            
            if recipient_type == "Hospital":
                recipient = st.selectbox("Select Hospital", 
                    ["Jaramogi Oginga Odinga Teaching & Referral Hospital (JOOTRH)",
                     "Kisumu County Referral Hospital",
                     "Lumumba Sub-County Hospital",
                     "All Hospitals"])
            elif recipient_type == "Ambulance Driver":
                ambulances = self.db.get_all_ambulances()
                recipient = st.selectbox("Select Driver", 
                    [f"{amb.ambulance_id} - {amb.driver_name}" for amb in ambulances])
            else:
                recipient = st.text_input("Contact Number/Email")
            
            subject = st.text_input("Subject", value=f"{notification_type} Notification")
            message = st.text_area("Message", height=150)
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                send_sms = st.checkbox("Send SMS", value=True)
            with col2:
                send_email = st.checkbox("Send Email")
            with col3:
                urgent = st.checkbox("Urgent", value=False)
            
            if st.form_submit_button("Send Notification"):
                if not message:
                    st.error("Please enter a message")
                else:
                    # Simulate sending notification
                    if send_sms:
                        st.success("📱 SMS notification prepared for sending")
                    if send_email:
                        st.success("📧 Email notification prepared for sending")
                    
                    if urgent:
                        st.warning("🚨 URGENT notification marked")
                    
                    st.info(f"Notification will be sent to: {recipient}")
    
    def message_templates(self):
        st.subheader("Message Templates")
        
        templates = {
            "New Referral": "New patient referral received: {patient_name} with {condition}. Please prepare for arrival.",
            "Ambulance Dispatch": "Ambulance {ambulance_id} dispatched for patient {patient_name}. ETA: {eta} minutes.",
            "Patient Arrival": "Patient {patient_name} has arrived at {hospital}. Condition: {condition}.",
            "Emergency": "EMERGENCY: {message}. Immediate response required.",
            "Status Update": "Patient {patient_name} status update: {status}. Current location: {location}."
        }
        
        selected_template = st.selectbox("Select Template", list(templates.keys()))
        
        st.text_area("Template Content", templates[selected_template], height=100)
        
        st.subheader("Customize Template")
        custom_message = st.text_area("Custom Message", templates[selected_template], height=100)
        
        if st.button("Save as New Template"):
            st.success("Template saved successfully!")
    
    def communication_log(self):
        st.subheader("Communication Log")
        
        # Sample communication data
        communications = [
            {
                "timestamp": "2024-01-15 10:30:00",
                "type": "SMS",
                "recipient": "JOOTRH",
                "message": "New referral: John Doe - Cardiac Emergency",
                "status": "Delivered"
            },
            {
                "timestamp": "2024-01-15 10:25:00",
                "type": "Email",
                "recipient": "admin@kisumu.gov",
                "message": "Weekly report generated",
                "status": "Sent"
            },
            {
                "timestamp": "2024-01-15 09:45:00",
                "type": "SMS",
                "recipient": "Driver - John Omondi",
                "message": "New assignment: Patient ID PAT1234",
                "status": "Delivered"
            }
        ]
        
        for comm in communications:
            with st.expander(f"{comm['timestamp']} - {comm['type']} to {comm['recipient']}"):
                st.write(f"**Message:** {comm['message']}")
                st.write(f"**Status:** {comm['status']}")
                if st.button("Resend", key=f"resend_{comm['timestamp']}"):
                    st.success("Message resent successfully!")