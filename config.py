import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # Database
    DATABASE_URL = os.getenv('DATABASE_URL', 'sqlite:///hospital_referral.db')
    
    # Twilio for SMS
    TWILIO_ACCOUNT_SID = os.getenv('TWILIO_ACCOUNT_SID')
    TWILIO_AUTH_TOKEN = os.getenv('TWILIO_AUTH_TOKEN')
    TWILIO_PHONE_NUMBER = os.getenv('TWILIO_PHONE_NUMBER')
    
    # Email
    SMTP_SERVER = os.getenv('SMTP_SERVER', 'smtp.gmail.com')
    SMTP_PORT = int(os.getenv('SMTP_PORT', 587))
    SMTP_USERNAME = os.getenv('SMTP_USERNAME')
    SMTP_PASSWORD = os.getenv('SMTP_PASSWORD')
    
    # Map Configuration
    DEFAULT_LATITUDE = -0.0916  # Kisumu coordinates
    DEFAULT_LONGITUDE = 34.7680
    DEFAULT_ZOOM = 10
    
    # App Settings
    PAGE_TITLE = "Kisumu County Hospital Referral System"
    PAGE_ICON = "🏥"
    LAYOUT = "wide"