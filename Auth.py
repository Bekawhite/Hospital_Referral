import streamlit as st
import hashlib

class Authentication:
    def __init__(self):
        self.credentials = {
            'usernames': {
                'admin': {
                    'password': self._hash_password('admin123'),
                    'email': 'admin@kisumu.gov',
                    'role': 'Admin',
                    'hospital': 'All Facilities'
                },
                'hospital_staff': {
                    'password': self._hash_password('staff123'),
                    'email': 'staff@joortrh.go.ke',
                    'role': 'Hospital Staff',
                    'hospital': 'Jaramogi Oginga Odinga Teaching & Referral Hospital (JOOTRH)'
                },
                'driver': {
                    'password': self._hash_password('driver123'),
                    'email': 'driver@kisumu.gov',
                    'role': 'Ambulance Driver',
                    'hospital': 'Ambulance Service'
                }
            }
        }
    
    def _hash_password(self, password):
        return hashlib.sha256(password.encode()).hexdigest()
    
    def authenticate_user(self, username, password):
        if username in self.credentials['usernames']:
            stored_password = self.credentials['usernames'][username]['password']
            if self._hash_password(password) == stored_password:
                return self.credentials['usernames'][username]
        return None
    
    def setup_auth_ui(self):
        """Setup authentication UI"""
        st.sidebar.title("🔐 Login")
        
        username = st.sidebar.text_input("Username")
        password = st.sidebar.text_input("Password", type="password")
        
        if st.sidebar.button("Login"):
            user = self.authenticate_user(username, password)
            if user:
                st.session_state.user = user
                st.session_state.authenticated = True
                st.sidebar.success(f"Welcome {user['role']}!")
                st.rerun()
            else:
                st.sidebar.error("Invalid credentials")
        
        if st.sidebar.button("Logout") and st.session_state.get('authenticated'):
            st.session_state.clear()
            st.rerun()
    
    def require_auth(self, roles=None):
        """Require authentication and specific roles"""
        if not st.session_state.get('authenticated'):
            st.warning("Please login to access this page")
            return False
        
        if roles and st.session_state.user['role'] not in roles:
            st.error(f"Access denied. Required roles: {', '.join(roles)}")
            return False
        
        return True