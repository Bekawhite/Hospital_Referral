import pydeck as pdk
import pandas as pd
import streamlit as st

class MapUtils:
    @staticmethod
    def create_live_map(hospitals_df, ambulances):
        """Create interactive map with hospitals and ambulances"""
        # Hospital layer
        hospital_layer = pdk.Layer(
            'ScatterplotLayer',
            hospitals_df,
            get_position=['longitude', 'latitude'],
            get_color='[0, 128, 0, 160]',
            get_radius=500,
            pickable=True,
            auto_highlight=True,
        )
        
        # Ambulance layer
        ambulance_data = []
        for ambulance in ambulances:
            color = [0, 0, 255] if ambulance.status == 'Available' else [255, 0, 0]
            ambulance_data.append({
                'longitude': ambulance.longitude,
                'latitude': ambulance.latitude,
                'name': ambulance.ambulance_id,
                'status': ambulance.status,
                'driver': ambulance.driver_name,
                'color': color
            })
        
        ambulance_layer = pdk.Layer(
            'ScatterplotLayer',
            ambulance_data,
            get_position=['longitude', 'latitude'],
            get_color='color',
            get_radius=300,
            pickable=True,
            auto_highlight=True,
        )
        
        # Route layer for ambulances on transfer
        route_layer = pdk.Layer(
            'LineLayer',
            MapUtils._get_route_data(ambulances),
            get_source_position='start',
            get_target_position='end',
            get_color='[255, 0, 0, 160]',
            get_width=5,
            pickable=True
        )
        
        view_state = pdk.ViewState(
            longitude=34.7680,
            latitude=-0.0916,
            zoom=10,
            pitch=0,
            bearing=0
        )
        
        r = pdk.Deck(
            layers=[hospital_layer, ambulance_layer, route_layer],
            initial_view_state=view_state,
            tooltip={
                'html': '''
                    <b>Name:</b> {name}<br/>
                    <b>Type:</b> {facility_type}<br/>
                    <b>Status:</b> {status}<br/>
                    <b>Driver:</b> {driver}
                ''',
                'style': {
                    'color': 'white'
                }
            }
        )
        
        return r
    
    @staticmethod
    def _get_route_data(ambulances):
        """Generate route data for ambulances on transfer"""
        routes = []
        for ambulance in ambulances:
            if ambulance.route and len(ambulance.route) > 1:
                for i in range(len(ambulance.route) - 1):
                    routes.append({
                        'start': [ambulance.route[i]['lon'], ambulance.route[i]['lat']],
                        'end': [ambulance.route[i+1]['lon'], ambulance.route[i+1]['lat']]
                    })
        return routes