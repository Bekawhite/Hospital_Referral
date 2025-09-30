from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import inch
import streamlit as st
from datetime import datetime

class PDFExporter:
    def __init__(self):
        self.styles = getSampleStyleSheet()
    
    def export_referral_form(self, patient, ambulance, output_path):
        doc = SimpleDocTemplate(output_path, pagesize=A4)
        story = []
        
        # Title
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=self.styles['Heading1'],
            fontSize=16,
            spaceAfter=30,
            alignment=1  # Center
        )
        story.append(Paragraph("HOSPITAL PATIENT REFERRAL FORM", title_style))
        story.append(Spacer(1, 20))
        
        # Patient Information
        patient_data = [
            ['Patient Information', ''],
            ['Patient ID:', patient.patient_id],
            ['Name:', patient.name],
            ['Age:', str(patient.age)],
            ['Condition:', patient.condition],
            ['Referring Physician:', patient.referring_physician]
        ]
        
        patient_table = Table(patient_data, colWidths=[2*inch, 4*inch])
        patient_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 12),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black)
        ]))
        story.append(patient_table)
        story.append(Spacer(1, 20))
        
        doc.build(story)
        return output_path
    
    def export_handover_form(self, handover_data, output_path):
        # Implementation for handover form PDF export
        pass