import sqlalchemy as db
from sqlalchemy import create_engine, Column, String, Integer, DateTime, JSON, Text, Boolean
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os
from datetime import datetime
import streamlit as st

Base = declarative_base()

class Patient(Base):
    __tablename__ = 'patients'
    
    patient_id = Column(String, primary_key=True)
    name = Column(String, nullable=False)
    age = Column(Integer, nullable=False)
    condition = Column(String, nullable=False)
    referring_hospital = Column(String, nullable=False)
    receiving_hospital = Column(String, nullable=False)
    referring_physician = Column(String, nullable=False)
    receiving_physician = Column(String)
    notes = Column(Text)
    vital_signs = Column(JSON)
    medical_history = Column(Text)
    current_medications = Column(Text)
    allergies = Column(Text)
    referral_time = Column(DateTime, default=datetime.utcnow)
    status = Column(String, default='Referred')
    assigned_ambulance = Column(String)
    created_by = Column(String)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class Ambulance(Base):
    __tablename__ = 'ambulances'
    
    ambulance_id = Column(String, primary_key=True)
    current_location = Column(String)
    latitude = Column(db.Float)
    longitude = Column(db.Float)
    status = Column(String, default='Available')
    driver_name = Column(String)
    driver_contact = Column(String)
    current_patient = Column(String)
    destination = Column(String)
    route = Column(JSON)
    start_time = Column(DateTime)
    current_step = Column(Integer, default=0)
    mission_complete = Column(Boolean, default=False)

class Referral(Base):
    __tablename__ = 'referrals'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    patient_id = Column(String, nullable=False)
    timestamp = Column(DateTime, default=datetime.utcnow)
    status = Column(String, default='Ambulance Dispatched')
    ambulance_id = Column(String)
    created_by = Column(String)

class HandoverForm(Base):
    __tablename__ = 'handover_forms'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    patient_id = Column(String, nullable=False)
    patient_name = Column(String)
    age = Column(Integer)
    condition = Column(String)
    referring_hospital = Column(String)
    receiving_hospital = Column(String)
    referring_physician = Column(String)
    receiving_physician = Column(String)
    transfer_time = Column(DateTime, default=datetime.utcnow)
    vital_signs = Column(JSON)
    medical_history = Column(Text)
    current_medications = Column(Text)
    allergies = Column(Text)
    notes = Column(Text)
    ambulance_id = Column(String)
    created_by = Column(String)

class Database:
    def __init__(self):
        # Use SQLite for development, Postgres for production
        if os.getenv('DATABASE_URL'):
            self.engine = create_engine(os.getenv('DATABASE_URL'))
        else:
            self.engine = create_engine('sqlite:///hospital_referral.db')
        
        Base.metadata.create_all(self.engine)
        Session = sessionmaker(bind=self.engine)
        self.session = Session()
    
    def add_patient(self, patient_data):
        patient = Patient(**patient_data)
        self.session.add(patient)
        self.session.commit()
        return patient
    
    def get_available_ambulances(self):
        return self.session.query(Ambulance).filter(Ambulance.status == 'Available').all()
    
    def update_ambulance_status(self, ambulance_id, status, patient_id=None):
        ambulance = self.session.query(Ambulance).filter(Ambulance.ambulance_id == ambulance_id).first()
        if ambulance:
            ambulance.status = status
            if patient_id:
                ambulance.current_patient = patient_id
            self.session.commit()
    
    def get_patient_by_id(self, patient_id):
        return self.session.query(Patient).filter(Patient.patient_id == patient_id).first()
    
    def get_all_patients(self):
        return self.session.query(Patient).all()
    
    def get_all_ambulances(self):
        return self.session.query(Ambulance).all()
    
    def add_referral(self, referral_data):
        referral = Referral(**referral_data)
        self.session.add(referral)
        self.session.commit()
        return referral
    
    def add_handover_form(self, handover_data):
        handover = HandoverForm(**handover_data)
        self.session.add(handover)
        self.session.commit()
        return handover