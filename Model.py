import pandas as pd
import numpy as np
from datetime import datetime

# Complete hospitals dataset for Kisumu County
hospitals_data = {
    'facility_name': [
        'Jaramogi Oginga Odinga Teaching & Referral Hospital (JOOTRH)',
        'Kisumu County Referral Hospital',
        'Lumumba Sub-County Hospital',
        'Ahero Sub-County Hospital',
        'Kombewa Sub-County / District Hospital',
        'Muhoroni County Hospital',
        'Nyakach Sub-County Hospital',
        'Chulaimbo Sub-County Hospital',
        'Masogo Sub-County (Sub-District) Hospital',
        'Nyando District Hospital',
        'Ober Kamoth Sub-County Hospital',
        'Rabuor Sub-County Hospital',
        'Nyangoma Sub-County Hospital',
        'Nyahera Sub-County Hospital',
        'Katito Sub-County Hospital',
        'Gita Sub-County Hospital',
        'Masogo Health Centre',
        'Victoria Hospital (public) Kisumu',
        'Kodiaga Prison Health Centre',
        'Kisumu District Hospital',
        'Migosi Health Centre',
        'Katito Health Centre',
        'Mbaka Oromo Health Centre',
        'Migere Health Centre',
        'Milenye Health Centre',
        'Minyange Dispensary',
        'Nduru Kadero Health Centre',
        'Newa Dispensary',
        'Nyakoko Dispensary',
        'Ojola Sub-County Hospital',
        'Simba Opepo Health Centre',
        'Songhor Health Centre',
        'St Marks Lela Health Centre',
        'Maseno University Health Centre',
        'Geta Health Centre',
        'Kadinda Health Centre',
        'Kochieng Health Centre',
        'Kodingo Health Centre',
        'Kolenyo Health Centre',
        'Kandu Health Centre'
    ],
    'latitude': [
        -0.0754, -0.0754, -0.1058, -0.1743, -0.1813, -0.1551, -0.2670,
        -0.1848, -0.1855, -0.3573, -0.3789, -0.2138, -0.1625, -0.1565,
        -0.4533, -0.3735, -0.1855, -0.0878, -0.0607, -0.0916, -0.1073,
        -0.4533, -0.2628, -0.1225, -0.1872, -0.2192, -0.1356, -0.2014,
        -0.2678, -0.1578, -0.3381, -0.2131, -0.0803, -0.0025, -0.4739,
        -0.2167, -0.3658, -0.0956, -0.4536, -0.2314
    ],
    'longitude': [
        34.7695, 34.7695, 34.7568, 34.9169, 34.6326, 35.1985, 35.0569,
        34.6163, 35.0386, 35.0006, 35.0299, 34.8817, 34.7794, 34.7508,
        34.9561, 34.9676, 35.0386, 34.7686, 34.7509, 34.7647, 34.7794,
        34.9561, 34.6061, 34.7553, 34.7781, 34.8331, 34.7381, 34.8289,
        34.9981, 34.8419, 34.9456, 35.1611, 34.6569, 34.6053, 34.9519,
        34.8419, 34.9606, 34.7658, 34.9564, 34.8489
    ],
    'facility_type': [
        'Referral Hospital', 'Referral Hospital', 'Sub-County Hospital', 
        'Sub-County Hospital', 'Sub-County Hospital', 'County Hospital',
        'Sub-County Hospital', 'Sub-County Hospital', 'Sub-County Hospital',
        'District Hospital', 'Sub-County Hospital', 'Sub-County Hospital',
        'Sub-County Hospital', 'Sub-County Hospital', 'Sub-County Hospital',
        'Sub-County Hospital', 'Health Centre', 'Private Hospital',
        'Prison Health Centre', 'District Hospital', 'Health Centre',
        'Health Centre', 'Health Centre', 'Health Centre', 'Health Centre',
        'Dispensary', 'Health Centre', 'Dispensary', 'Dispensary',
        'Sub-County Hospital', 'Health Centre', 'Health Centre', 'Health Centre',
        'University Health Centre', 'Health Centre', 'Health Centre',
        'Health Centre', 'Health Centre', 'Health Centre', 'Health Centre'
    ],
    'capacity': [
        500, 400, 100, 100, 100, 75, 75, 78, 77, 80, 70, 60, 65, 50, 52,
        40, 42, 30, 35, 20, 20, 25, 15, 24, 15, 10, 19, 5, 19, 10, 5, 15,
        17, 16, 45, 30, 29, 55, 30, 30
    ],
    'ambulance_services': [
        'Available', 'Available', 'Limited', 'Limited', 'Limited', 'Limited',
        'Limited', 'Limited', 'Limited', 'Limited', 'Limited', 'Limited',
        'Limited', 'Limited', 'Limited', 'Limited', 'Limited', 'Limited',
        'Limited', 'Limited', 'Limited', 'Limited', 'Limited', 'Limited',
        'Limited', 'Limited', 'Limited', 'Limited', 'Limited', 'Limited',
        'Limited', 'Limited', 'Limited', 'Limited', 'Limited', 'Limited',
        'Limited', 'Limited', 'Limited', 'Limited'
    ],
    'contact_number': [
        '+254-57-2055000', '+254-57-2021578', '+254-57-2023456', '+254-57-2034567',
        '+254-57-2045678', '+254-57-2056789', '+254-57-2067890', '+254-57-2078901',
        '+254-57-2089012', '+254-57-2090123', '+254-57-2101234', '+254-57-2112345',
        '+254-57-2123456', '+254-57-2134567', '+254-57-2145678', '+254-57-2156789',
        '+254-57-2167890', '+254-57-2178901', '+254-57-2189012', '+254-57-2190123',
        '+254-57-2201234', '+254-57-2212345', '+254-57-2223456', '+254-57-2234567',
        '+254-57-2245678', '+254-57-2256789', '+254-57-2267890', '+254-57-2278901',
        '+254-57-2289012', '+254-57-2290123', '+254-57-2301234', '+254-57-2312345',
        '+254-57-2323456', '+254-57-2334567', '+254-57-2345678', '+254-57-2356789',
        '+254-57-2367890', '+254-57-2378901', '+254-57-2389012', '+254-57-2390123'
    ]
}

# Create hospitals DataFrame
hospitals_df = pd.DataFrame(hospitals_data)

# Complete ambulances dataset
ambulances_data = {
    'ambulance_id': [
        'KBA 453D', 'KBC 217F', 'KBD 389G', 'KBE 142H', 'KBF 561J', 
        'KBG 774K', 'KBH 238L', 'KBJ 965M', 'KBK 482N', 'KBL 751P',
        'KBM 312Q', 'KBN 864R', 'KBP 459S', 'KBQ 287T', 'KBR 913U',
        'KBS 506V', 'KBT 678W', 'KBU 134X', 'KBV 925Y', 'KBX 743Z'
    ],
    'current_location': [
        'Jaramogi Oginga Odinga Teaching & Referral Hospital (JOOTRH)',
        'Jaramogi Oginga Odinga Teaching & Referral Hospital (JOOTRH)',
        'Jaramogi Oginga Odinga Teaching & Referral Hospital (JOOTRH)',
        'Jaramogi Oginga Odinga Teaching & Referral Hospital (JOOTRH)',
        'Jaramogi Oginga Odinga Teaching & Referral Hospital (JOOTRH)',
        'Jaramogi Oginga Odinga Teaching & Referral Hospital (JOOTRH)',
        'Jaramogi Oginga Odinga Teaching & Referral Hospital (JOOTRH)',
        'Jaramogi Oginga Odinga Teaching & Referral Hospital (JOOTRH)',
        'Jaramogi Oginga Odinga Teaching & Referral Hospital (JOOTRH)',
        'Jaramogi Oginga Odinga Teaching & Referral Hospital (JOOTRH)',
        'Kisumu County Referral Hospital',
        'Kisumu County Referral Hospital',
        'Kisumu County Referral Hospital',
        'Kisumu County Referral Hospital',
        'Kisumu County Referral Hospital',
        'Kisumu County Referral Hospital',
        'Kisumu County Referral Hospital',
        'Lumumba Sub-County Hospital',
        'Lumumba Sub-County Hospital',
        'Ahero Sub-County Hospital'
    ],
    'latitude': [
        -0.0754, -0.0754, -0.0754, -0.0754, -0.0754, -0.0754, -0.0754,
        -0.0754, -0.0754, -0.0754, -0.0754, -0.0754, -0.0754, -0.0754,
        -0.0754, -0.0754, -0.0754, -0.1058, -0.1058, -0.1743
    ],
    'longitude': [
        34.7695, 34.7695, 34.7695, 34.7695, 34.7695, 34.7695, 34.7695,
        34.7695, 34.7695, 34.7695, 34.7695, 34.7695, 34.7695, 34.7695,
        34.7695, 34.7695, 34.7695, 34.7568, 34.7568, 34.9169
    ],
    'status': [
        'Available', 'Available', 'Available', 'Available', 'Available',
        'Available', 'Available', 'Available', 'Available', 'Available',
        'Available', 'Available', 'Available', 'Available', 'Available',
        'Available', 'Available', 'Available', 'Available', 'Available'
    ],
    'driver_name': [
        'John Omondi', 'Mary Achieng', 'Paul Otieno', 'Susan Akinyi', 'David Owino',
        'James Okoth', 'Grace Atieno', 'Peter Onyango', 'Alice Adhiambo', 'Robert Ochieng',
        'Sarah Nyongesa', 'Michael Odhiambo', 'Elizabeth Awuor', 'Daniel Omondi', 'Lucy Anyango',
        'Brian Ouma', 'Patricia Adongo', 'Samuel Owuor', 'Rebecca Aoko', 'Kevin Onyango'
    ],
    'driver_contact': [
        '+254712345678', '+254723456789', '+254734567890', '+254745678901', '+254756789012',
        '+254767890123', '+254778901234', '+254789012345', '+254790123456', '+254701234567',
        '+254712345679', '+254723456780', '+254734567891', '+254745678902', '+254756789013',
        '+254767890124', '+254778901235', '+254789012346', '+254790123457', '+254701234568'
    ],
    'ambulance_type': [
        'Advanced Life Support', 'Basic Life Support', 'Basic Life Support', 
        'Advanced Life Support', 'Basic Life Support', 'Basic Life Support',
        'Advanced Life Support', 'Basic Life Support', 'Basic Life Support',
        'Advanced Life Support', 'Basic Life Support', 'Basic Life Support',
        'Advanced Life Support', 'Basic Life Support', 'Basic Life Support',
        'Advanced Life Support', 'Basic Life Support', 'Basic Life Support',
        'Basic Life Support', 'Advanced Life Support'
    ],
    'equipment': [
        'Defibrillator, Ventilator, Monitor', 'Basic equipment', 'Basic equipment',
        'Defibrillator, Ventilator, Monitor', 'Basic equipment', 'Basic equipment',
        'Defibrillator, Ventilator, Monitor', 'Basic equipment', 'Basic equipment',
        'Defibrillator, Ventilator, Monitor', 'Basic equipment', 'Basic equipment',
        'Defibrillator, Ventilator, Monitor', 'Basic equipment', 'Basic equipment',
        'Defibrillator, Ventilator, Monitor', 'Basic equipment', 'Basic equipment',
        'Basic equipment', 'Defibrillator, Ventilator, Monitor'
    ]
}

# Create ambulances DataFrame
ambulances_df = pd.DataFrame(ambulances_data)

class Patient:
    def __init__(self, name, age, condition, referring_hospital, receiving_hospital, 
                 referring_physician, receiving_physician, notes):
        self.patient_id = f"PAT{np.random.randint(1000, 9999)}"
        self.name = name
        self.age = age
        self.condition = condition
        self.referring_hospital = referring_hospital
        self.receiving_hospital = receiving_hospital
        self.referring_physician = referring_physician
        self.receiving_physician = receiving_physician
        self.notes = notes
        self.vital_signs = {}
        self.medical_history = ""
        self.current_medications = ""
        self.allergies = ""
        self.referral_time = datetime.now()
        self.status = "Referred"
        self.assigned_ambulance = None
        
    def update_vital_signs(self, bp, heart_rate, temperature, spo2):
        self.vital_signs = {
            'blood_pressure': bp,
            'heart_rate': heart_rate,
            'temperature': temperature,
            'oxygen_saturation': spo2
        }
    
    def add_medical_info(self, history, medications, allergies):
        self.medical_history = history
        self.current_medications = medications
        self.allergies = allergies
    
    def to_dict(self):
        return {
            'patient_id': self.patient_id,
            'name': self.name,
            'age': self.age,
            'condition': self.condition,
            'referring_hospital': self.referring_hospital,
            'receiving_hospital': self.receiving_hospital,
            'referring_physician': self.referring_physician,
            'receiving_physician': self.receiving_physician,
            'notes': self.notes,
            'vital_signs': self.vital_signs,
            'medical_history': self.medical_history,
            'current_medications': self.current_medications,
            'allergies': self.allergies,
            'referral_time': self.referral_time,
            'status': self.status,
            'assigned_ambulance': self.assigned_ambulance
        }

class Ambulance:
    def __init__(self, ambulance_id, current_location, latitude, longitude, status, driver_name, driver_contact):
        self.ambulance_id = ambulance_id
        self.current_location = current_location
        self.latitude = latitude
        self.longitude = longitude
        self.status = status
        self.driver_name = driver_name
        self.driver_contact = driver_contact
        self.current_patient = None
        self.destination = None
        self.route = []
        self.start_time = None
        self.current_step = 0
        self.mission_complete = False
        
    def assign_mission(self, patient, referring_hospital_lat, referring_hospital_lon, 
                      receiving_hospital_lat, receiving_hospital_lon):
        self.current_patient = patient
        self.destination = patient.receiving_hospital
        self.status = "On Transfer"
        self.start_time = datetime.now()
        self.current_step = 0
        self.mission_complete = False
        
        # Calculate route from current position to referring hospital, then to receiving hospital
        self.calculate_route(referring_hospital_lat, referring_hospital_lon, 
                           receiving_hospital_lat, receiving_hospital_lon)
        patient.status = "Ambulance Dispatched"
        patient.assigned_ambulance = self.ambulance_id
        
    def calculate_route(self, ref_lat, ref_lon, rec_lat, rec_lon):
        # Route from current position to referring hospital
        steps1 = 5
        route_part1 = []
        for i in range(steps1 + 1):
            lat = self.latitude + (ref_lat - self.latitude) * (i / steps1)
            lon = self.longitude + (ref_lon - self.longitude) * (i / steps1)
            route_part1.append((lat, lon))
        
        # Route from referring hospital to receiving hospital
        steps2 = 10
        route_part2 = []
        for i in range(steps2 + 1):
            lat = ref_lat + (rec_lat - ref_lat) * (i / steps2)
            lon = ref_lon + (rec_lon - ref_lon) * (i / steps2)
            route_part2.append((lat, lon))
        
        self.route = route_part1 + route_part2[1:]  # Skip duplicate point
    
    def update_position(self):
        if self.current_step < len(self.route):
            self.latitude, self.longitude = self.route[self.current_step]
            self.current_step += 1
            
            # Update patient status based on progress
            if self.current_patient:
                if self.current_step < len(self.route) // 2:
                    self.current_patient.status = "Ambulance En Route to Patient"
                elif self.current_step == len(self.route) // 2:
                    self.current_patient.status = "Patient Picked Up"
                elif self.current_step < len(self.route):
                    self.current_patient.status = "Transporting to Destination"
                else:
                    self.current_patient.status = "Arrived at Destination"
                    self.status = "Available"
                    self.mission_complete = True
            return True
        else:
            if self.current_patient:
                self.current_patient.status = "Arrived at Destination"
            self.status = "Available"
            self.mission_complete = True
            return False
    
    def complete_mission(self):
        self.current_patient = None
        self.destination = None
        self.route = []
        self.status = "Available"
        self.start_time = None
        self.current_step = 0
        self.mission_complete = False

# Helper functions
def get_hospital_by_name(name):
    """Get hospital details by name"""
    hospital = hospitals_df[hospitals_df['facility_name'] == name]
    if not hospital.empty:
        return hospital.iloc[0]
    return None

def get_ambulance_by_id(ambulance_id):
    """Get ambulance details by ID"""
    ambulance = ambulances_df[ambulances_df['ambulance_id'] == ambulance_id]
    if not ambulance.empty:
        return ambulance.iloc[0]
    return None

def get_available_ambulances():
    """Get list of available ambulances"""
    return ambulances_df[ambulances_df['status'] == 'Available']

def get_hospitals_by_type(facility_type):
    """Get hospitals by facility type"""
    return hospitals_df[hospitals_df['facility_type'] == facility_type]

def get_nearest_hospital(latitude, longitude, facility_type=None):
    """Find nearest hospital to given coordinates"""
    hospitals = hospitals_df.copy()
    
    # Calculate distance (simplified - in production use proper geospatial calculations)
    hospitals['distance'] = np.sqrt(
        (hospitals['latitude'] - latitude)**2 + 
        (hospitals['longitude'] - longitude)**2
    )
    
    if facility_type:
        hospitals = hospitals[hospitals['facility_type'] == facility_type]
    
    if not hospitals.empty:
        return hospitals.nsmallest(1, 'distance').iloc[0]
    return None