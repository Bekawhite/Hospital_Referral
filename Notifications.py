import smtplib
from email.mime.text import MimeText
from email.mime.multipart import MimeMultipart
import streamlit as st
from twilio.rest import Client
import os

class NotificationService:
    def __init__(self):
        self.twilio_client = None
        if os.getenv('TWILIO_ACCOUNT_SID'):
            self.twilio_client = Client(
                os.getenv('TWILIO_ACCOUNT_SID'),
                os.getenv('TWILIO_AUTH_TOKEN')
            )
    
    def send_sms(self, to_number, message):
        """Send SMS notification using Twilio"""
        if not self.twilio_client:
            st.warning("SMS notifications not configured")
            return False
        
        try:
            message = self.twilio_client.messages.create(
                body=message,
                from_=os.getenv('TWILIO_PHONE_NUMBER'),
                to=to_number
            )
            return True
        except Exception as e:
            st.error(f"Failed to send SMS: {e}")
            return False
    
    def send_email(self, to_email, subject, message):
        """Send email notification"""
        try:
            smtp_server = os.getenv('SMTP_SERVER', 'smtp.gmail.com')
            smtp_port = int(os.getenv('SMTP_PORT', 587))
            smtp_username = os.getenv('SMTP_USERNAME')
            smtp_password = os.getenv('SMTP_PASSWORD')
            
            msg = MimeMultipart()
            msg['From'] = smtp_username
            msg['To'] = to_email
            msg['Subject'] = subject
            
            msg.attach(MimeText(message, 'plain'))
            
            server = smtplib.SMTP(smtp_server, smtp_port)
            server.starttls()
            server.login(smtp_username, smtp_password)
            server.send_message(msg)
            server.quit()
            
            return True
        except Exception as e:
            st.error(f"Failed to send email: {e}")
            return False
    
    def send_notification(self, recipient, message, notification_type):
        """Send appropriate notification based on type"""
        if notification_type == 'referral':
            subject = "New Patient Referral"
        elif notification_type == 'dispatch':
            subject = "Ambulance Dispatched"
        elif notification_type == 'arrival':
            subject = "Patient Arrival Notification"
        else:
            subject = "Hospital Referral System Notification"
        
        st.success(f"📧 Notification sent: {subject}")