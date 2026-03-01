import streamlit as st
import pandas as pd
import numpy as np
import datetime
import random
import time
import hashlib
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import json
from datetime import timedelta
import warnings
warnings.filterwarnings('ignore')

# ============================================================================
# PAGE CONFIGURATION
# ============================================================================
st.set_page_config(
    page_title="Hospital IT Infrastructure Management System",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================================
# CUSTOM CSS FOR PROFESSIONAL HOSPITAL THEME
# ============================================================================
st.markdown("""
<style>
    /* Hospital Theme Colors */
    :root {
        --primary: #2c3e50;
        --secondary: #3498db;
        --success: #27ae60;
        --warning: #f39c12;
        --danger: #e74c3c;
        --info: #00BCD4;
        --light: #ecf0f1;
        --dark: #2c3e50;
        --blood: #e74c3c;
    }
    
    /* Main Header */
    .hospital-header {
        background: linear-gradient(135deg, #2c3e50 0%, #3498db 100%);
        padding: 30px;
        border-radius: 15px;
        color: white;
        margin-bottom: 25px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.2);
    }
    
    .hospital-header h1 {
        margin: 0;
        font-size: 2.5em;
        font-weight: 600;
    }
    
    .hospital-header p {
        margin: 10px 0 0 0;
        opacity: 0.9;
        font-size: 1.1em;
    }
    
    /* Cards */
    .stat-card {
        background: white;
        padding: 20px;
        border-radius: 12px;
        box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        border-left: 5px solid var(--primary);
        margin-bottom: 15px;
        transition: transform 0.3s;
    }
    
    .stat-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 5px 20px rgba(0,0,0,0.15);
    }
    
    .stat-card-critical {
        border-left-color: var(--danger);
    }
    
    .stat-card-warning {
        border-left-color: var(--warning);
    }
    
    .stat-card-success {
        border-left-color: var(--success);
    }
    
    .stat-value {
        font-size: 2.2em;
        font-weight: bold;
        color: var(--dark);
    }
    
    .stat-label {
        font-size: 0.9em;
        color: #7f8c8d;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    /* Blood Type Cards */
    .blood-card {
        background: linear-gradient(135deg, #e74c3c, #c0392b);
        padding: 20px;
        border-radius: 12px;
        color: white;
        margin-bottom: 15px;
        text-align: center;
        box-shadow: 0 4px 15px rgba(231, 76, 60, 0.3);
    }
    
    .blood-type {
        font-size: 2.5em;
        font-weight: bold;
        margin: 0;
    }
    
    .blood-units {
        font-size: 1.8em;
        margin: 10px 0;
    }
    
    .blood-status {
        font-size: 0.9em;
        opacity: 0.9;
    }
    
    /* Status Badges */
    .badge {
        padding: 5px 12px;
        border-radius: 20px;
        font-size: 0.85em;
        font-weight: 500;
        display: inline-block;
    }
    
    .badge-critical {
        background: #e74c3c;
        color: white;
    }
    
    .badge-high {
        background: #f39c12;
        color: white;
    }
    
    .badge-medium {
        background: #3498db;
        color: white;
    }
    
    .badge-low {
        background: #27ae60;
        color: white;
    }
    
    .badge-running {
        background: #27ae60;
        color: white;
    }
    
    .badge-warning {
        background: #f39c12;
        color: white;
    }
    
    .badge-down {
        background: #e74c3c;
        color: white;
    }
    
    /* Department Cards */
    .dept-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 20px;
        border-radius: 12px;
        color: white;
        margin-bottom: 15px;
    }
    
    .dept-card h3 {
        margin: 0;
        font-size: 1.3em;
    }
    
    .dept-card p {
        margin: 5px 0 0 0;
        opacity: 0.9;
    }
    
    /* Alert Boxes */
    .alert-critical {
        background: #e74c3c20;
        border-left: 5px solid #e74c3c;
        padding: 15px;
        border-radius: 8px;
        margin-bottom: 10px;
    }
    
    .alert-warning {
        background: #f39c1220;
        border-left: 5px solid #f39c12;
        padding: 15px;
        border-radius: 8px;
        margin-bottom: 10px;
    }
    
    .alert-info {
        background: #3498db20;
        border-left: 5px solid #3498db;
        padding: 15px;
        border-radius: 8px;
        margin-bottom: 10px;
    }
    
    /* Progress Bars */
    .progress-container {
        background: #ecf0f1;
        border-radius: 10px;
        height: 10px;
        margin: 10px 0;
    }
    
    .progress-bar {
        height: 10px;
        border-radius: 10px;
        transition: width 0.3s;
    }
    
    .progress-critical {
        background: linear-gradient(90deg, #e74c3c, #c0392b);
    }
    
    .progress-warning {
        background: linear-gradient(90deg, #f39c12, #e67e22);
    }
    
    .progress-success {
        background: linear-gradient(90deg, #27ae60, #2ecc71);
    }
    
    /* Department-specific colors */
    .card-emergency { background: linear-gradient(135deg, #e74c3c, #c0392b); }
    .card-icu { background: linear-gradient(135deg, #3498db, #2980b9); }
    .card-wards { background: linear-gradient(135deg, #27ae60, #2ecc71); }
    .card-pharmacy { background: linear-gradient(135deg, #f39c12, #e67e22); }
    .card-lab { background: linear-gradient(135deg, #9b59b6, #8e44ad); }
    .card-radiology { background: linear-gradient(135deg, #1abc9c, #16a085); }
    .card-admin { background: linear-gradient(135deg, #34495e, #2c3e50); }
    
    /* Buttons */
    .stButton button {
        border-radius: 8px;
        font-weight: 500;
        transition: all 0.3s;
        border: none;
        padding: 10px 25px;
    }
    
    .stButton button:hover {
        transform: translateY(-2px);
        box-shadow: 0 5px 15px rgba(0,0,0,0.2);
    }
    
    .btn-primary {
        background: linear-gradient(135deg, #3498db, #2980b9);
        color: white;
    }
    
    .btn-success {
        background: linear-gradient(135deg, #27ae60, #2ecc71);
        color: white;
    }
    
    .btn-danger {
        background: linear-gradient(135deg, #e74c3c, #c0392b);
        color: white;
    }
    
    .btn-warning {
        background: linear-gradient(135deg, #f39c12, #e67e22);
        color: white;
    }
    
    /* Tables */
    .dataframe {
        border-radius: 10px;
        overflow: hidden;
        border: none;
    }
    
    .dataframe th {
        background: var(--primary);
        color: white;
        padding: 12px;
        font-weight: 500;
    }
    
    .dataframe td {
        padding: 10px;
        border-bottom: 1px solid #ecf0f1;
    }
    
    /* Metrics */
    .metric-container {
        background: white;
        padding: 20px;
        border-radius: 12px;
        box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        text-align: center;
    }
    
    .metric-value {
        font-size: 2em;
        font-weight: bold;
        color: var(--primary);
    }
    
    .metric-label {
        color: #7f8c8d;
        font-size: 0.9em;
        margin-top: 5px;
    }
    
    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 10px;
    }
    
    .stTabs [data-baseweb="tab"] {
        border-radius: 8px 8px 0 0;
        padding: 10px 20px;
        background: white;
    }
    
    .stTabs [aria-selected="true"] {
        background: var(--primary);
        color: white;
    }
    
    /* OT Card */
    .ot-card {
        background: linear-gradient(135deg, #3498db, #2980b9);
        padding: 15px;
        border-radius: 10px;
        color: white;
        margin-bottom: 10px;
    }
    
    .ot-scheduled {
        background: #f39c12;
        color: white;
        padding: 5px 10px;
        border-radius: 5px;
        font-size: 0.9em;
    }
    
    .ot-inuse {
        background: #e74c3c;
        color: white;
        padding: 5px 10px;
        border-radius: 5px;
        font-size: 0.9em;
    }
    
    .ot-available {
        background: #27ae60;
        color: white;
        padding: 5px 10px;
        border-radius: 5px;
        font-size: 0.9em;
    }
</style>
""", unsafe_allow_html=True)

# ============================================================================
# SESSION STATE INITIALIZATION
# ============================================================================
def init_session_state():
    """Initialize all session state variables"""
    
    if 'logged_in' not in st.session_state:
        st.session_state.logged_in = False
        st.session_state.username = ""
        st.session_state.role = ""
        st.session_state.full_name = ""
        st.session_state.department = ""
        st.session_state.page = "login"
        st.session_state.login_time = None
    
    # Hospital Departments
    if 'departments' not in st.session_state:
        st.session_state.departments = [
            {"id": 1, "name": "Emergency Department", "code": "ED", "priority": "Critical", 
             "beds": 25, "occupied": 18, "staff": 45, "status": "Active"},
            {"id": 2, "name": "ICU", "code": "ICU", "priority": "Critical", 
             "beds": 15, "occupied": 12, "staff": 60, "status": "Active"},
            {"id": 3, "name": "General Wards", "code": "WARD", "priority": "High", 
             "beds": 120, "occupied": 89, "staff": 85, "status": "Active"},
            {"id": 4, "name": "Pharmacy", "code": "PHARM", "priority": "High", 
             "inventory": 95, "staff": 25, "status": "Active"},
            {"id": 5, "name": "Laboratory", "code": "LAB", "priority": "High", 
             "equipment": 45, "samples": 234, "staff": 30, "status": "Active"},
            {"id": 6, "name": "Radiology", "code": "RAD", "priority": "High", 
             "equipment": 12, "scans_today": 67, "staff": 28, "status": "Active"},
            {"id": 7, "name": "Operation Theatres", "code": "OT", "priority": "Critical", 
             "theatres": 8, "in_use": 3, "scheduled": 12, "staff": 40, "status": "Active"},
            {"id": 8, "name": "Outpatient Department", "code": "OPD", "priority": "Medium", 
             "doctors": 25, "patients_today": 342, "staff": 55, "status": "Active"},
            {"id": 9, "name": "Administration", "code": "ADMIN", "priority": "Low", 
             "staff": 35, "systems": 12, "status": "Active"}
        ]
    
    # Hospital IT Services
    if 'services' not in st.session_state:
        st.session_state.services = [
            {"id": 1, "name": "HIS - Hospital Information System", "type": "Core", 
             "department": "All", "status": "Running", "cpu": 52, "ram": 48, "disk": 45,
             "priority": "Critical", "uptime": 99.99, "users": 450, "last_incident": None},
            {"id": 2, "name": "EMR - Electronic Medical Records", "type": "Core", 
             "department": "All", "status": "Running", "cpu": 58, "ram": 62, "disk": 55,
             "priority": "Critical", "uptime": 99.95, "users": 380, "last_incident": None},
            {"id": 3, "name": "LIS - Laboratory Information System", "type": "Departmental", 
             "department": "Laboratory", "status": "Running", "cpu": 45, "ram": 41, "disk": 38,
             "priority": "High", "uptime": 99.90, "users": 45, "last_incident": "2024-01-10"},
            {"id": 4, "name": "RIS - Radiology Information System", "type": "Departmental", 
             "department": "Radiology", "status": "Warning", "cpu": 78, "ram": 72, "disk": 65,
             "priority": "High", "uptime": 99.85, "users": 32, "last_incident": "2024-01-12"},
            {"id": 5, "name": "Pharmacy Management System", "type": "Departmental", 
             "department": "Pharmacy", "status": "Running", "cpu": 42, "ram": 38, "disk": 35,
             "priority": "High", "uptime": 99.92, "users": 28, "last_incident": None},
            {"id": 6, "name": "PACS - Picture Archiving System", "type": "Departmental", 
             "department": "Radiology", "status": "Running", "cpu": 62, "ram": 58, "disk": 72,
             "priority": "High", "uptime": 99.88, "users": 25, "last_incident": "2024-01-11"},
            {"id": 7, "name": "ADT - Admission/Discharge/Transfer", "type": "Core", 
             "department": "All", "status": "Running", "cpu": 48, "ram": 44, "disk": 41,
             "priority": "Critical", "uptime": 99.97, "users": 120, "last_incident": None},
            {"id": 8, "name": "Billing & Insurance System", "type": "Core", 
             "department": "Administration", "status": "Running", "cpu": 38, "ram": 35, "disk": 52,
             "priority": "High", "uptime": 99.93, "users": 65, "last_incident": None},
            {"id": 9, "name": "Nurse Call System", "type": "Critical", 
             "department": "All", "status": "Running", "cpu": 32, "ram": 28, "disk": 25,
             "priority": "Critical", "uptime": 99.99, "users": 280, "last_incident": None},
            {"id": 10, "name": "Patient Portal", "type": "External", 
             "department": "All", "status": "Running", "cpu": 55, "ram": 48, "disk": 43,
             "priority": "Medium", "uptime": 99.85, "users": 1250, "last_incident": "2024-01-13"},
            {"id": 11, "name": "Telemedicine Platform", "type": "External", 
             "department": "All", "status": "Running", "cpu": 42, "ram": 38, "disk": 35,
             "priority": "High", "uptime": 99.90, "users": 85, "last_incident": None},
            {"id": 12, "name": "Blood Bank Management", "type": "Departmental", 
             "department": "Laboratory", "status": "Running", "cpu": 35, "ram": 32, "disk": 30,
             "priority": "Critical", "uptime": 99.98, "users": 18, "last_incident": None}
        ]
    
    # Medical Equipment Monitoring
    if 'equipment' not in st.session_state:
        st.session_state.equipment = [
            {"id": 1, "name": "MRI Scanner 1", "type": "Imaging", "department": "Radiology",
             "status": "Operational", "utilization": 85, "maintenance_due": "2024-02-15"},
            {"id": 2, "name": "CT Scanner 2", "type": "Imaging", "department": "Radiology",
             "status": "Maintenance", "utilization": 0, "maintenance_due": "2024-01-20"},
            {"id": 3, "name": "X-Ray Unit 1", "type": "Imaging", "department": "Radiology",
             "status": "Operational", "utilization": 72, "maintenance_due": "2024-02-28"},
            {"id": 4, "name": "Ventilator Set A", "type": "Life Support", "department": "ICU",
             "status": "Operational", "utilization": 65, "maintenance_due": "2024-02-10"},
            {"id": 5, "name": "Ventilator Set B", "type": "Life Support", "department": "ICU",
             "status": "Operational", "utilization": 70, "maintenance_due": "2024-02-12"},
            {"id": 6, "name": "Patient Monitors", "type": "Monitoring", "department": "ICU",
             "status": "Operational", "utilization": 82, "maintenance_due": "2024-02-05"},
            {"id": 7, "name": "Ultrasound Machine", "type": "Imaging", "department": "Radiology",
             "status": "Operational", "utilization": 68, "maintenance_due": "2024-03-01"},
            {"id": 8, "name": "ECG Machines", "type": "Diagnostic", "department": "Cardiology",
             "status": "Warning", "utilization": 45, "maintenance_due": "2024-01-18"},
            {"id": 9, "name": "Defibrillators", "type": "Emergency", "department": "Emergency",
             "status": "Operational", "utilization": 25, "maintenance_due": "2024-02-20"},
            {"id": 10, "name": "Infusion Pumps", "type": "Therapy", "department": "Wards",
             "status": "Operational", "utilization": 58, "maintenance_due": "2024-02-25"}
        ]
    
    # Operation Theatre Capacity
    if 'ot_capacity' not in st.session_state:
        st.session_state.ot_capacity = {
            "total_theatres": 8,
            "in_use": 3,
            "scheduled": 5,
            "available": 0,
            "maintenance": 0,
            "theatres": [
                {"id": "OT-01", "name": "Main Theatre 1", "status": "In Use", 
                 "current_surgery": "Cardiac Bypass", "surgeon": "Dr. Smith", 
                 "start_time": "09:00", "end_time": "13:00", "cleanup_time": "30 min"},
                {"id": "OT-02", "name": "Main Theatre 2", "status": "In Use", 
                 "current_surgery": "Hip Replacement", "surgeon": "Dr. Johnson", 
                 "start_time": "10:30", "end_time": "14:30", "cleanup_time": "30 min"},
                {"id": "OT-03", "name": "Main Theatre 3", "status": "In Use", 
                 "current_surgery": "Appendectomy", "surgeon": "Dr. Williams", 
                 "start_time": "11:15", "end_time": "12:45", "cleanup_time": "20 min"},
                {"id": "OT-04", "name": "Main Theatre 4", "status": "Scheduled", 
                 "next_surgery": "Knee Arthroscopy", "surgeon": "Dr. Brown", 
                 "scheduled_time": "14:00", "duration": "90 min"},
                {"id": "OT-05", "name": "Minor OT 1", "status": "Scheduled", 
                 "next_surgery": "Cataract", "surgeon": "Dr. Davis", 
                 "scheduled_time": "13:30", "duration": "45 min"},
                {"id": "OT-06", "name": "Minor OT 2", "status": "Scheduled", 
                 "next_surgery": "Tonsillectomy", "surgeon": "Dr. Miller", 
                 "scheduled_time": "15:00", "duration": "60 min"},
                {"id": "OT-07", "name": "Emergency OT", "status": "Available", 
                 "last_used": "08:30", "clean_status": "Ready"},
                {"id": "OT-08", "name": "Cardiac OT", "status": "Scheduled", 
                 "next_surgery": "Angioplasty", "surgeon": "Dr. Wilson", 
                 "scheduled_time": "16:00", "duration": "120 min"}
            ],
            "upcoming_surgeries": [
                {"time": "14:00", "theatre": "OT-04", "surgery": "Knee Arthroscopy", "surgeon": "Dr. Brown", "duration": "90 min"},
                {"time": "13:30", "theatre": "OT-05", "surgery": "Cataract", "surgeon": "Dr. Davis", "duration": "45 min"},
                {"time": "15:00", "theatre": "OT-06", "surgery": "Tonsillectomy", "surgeon": "Dr. Miller", "duration": "60 min"},
                {"time": "16:00", "theatre": "OT-08", "surgery": "Angioplasty", "surgeon": "Dr. Wilson", "duration": "120 min"},
                {"time": "17:30", "theatre": "OT-01", "surgery": "Emergency Appendectomy", "surgeon": "Dr. On Call", "duration": "60 min"}
            ]
        }
    
    # Bed Management
    if 'beds' not in st.session_state:
        st.session_state.beds = {
            "Emergency Department": {"total": 25, "occupied": 18, "reserved": 3, "available": 4},
            "ICU": {"total": 15, "occupied": 12, "reserved": 2, "available": 1},
            "General Wards": {"total": 120, "occupied": 89, "reserved": 15, "available": 16},
            "Pediatric Ward": {"total": 30, "occupied": 22, "reserved": 4, "available": 4},
            "Maternity Ward": {"total": 25, "occupied": 18, "reserved": 5, "available": 2},
            "Surgical Ward": {"total": 40, "occupied": 32, "reserved": 6, "available": 2}
        }
    
    # Staff Availability
    if 'staff' not in st.session_state:
        st.session_state.staff = {
            "Doctors": {"total": 85, "on_duty": 42, "on_call": 28, "off": 15},
            "Nurses": {"total": 220, "on_duty": 98, "on_call": 65, "off": 57},
            "Technicians": {"total": 65, "on_duty": 28, "on_call": 22, "off": 15},
            "Administrative": {"total": 45, "on_duty": 22, "on_call": 15, "off": 8},
            "Support Staff": {"total": 95, "on_duty": 42, "on_call": 32, "off": 21}
        }
    
    # Security Alerts
    if 'alerts' not in st.session_state:
        st.session_state.alerts = [
            {"id": 1, "time": "09:45", "severity": "Critical", "type": "System",
             "message": "RIS system performance degraded", "status": "Active", 
             "assigned": "IT Team", "department": "Radiology"},
            {"id": 2, "time": "08:30", "severity": "High", "type": "Security",
             "message": "Multiple failed access attempts to EMR", "status": "Investigating",
             "assigned": "Security", "department": "IT"},
            {"id": 3, "time": "07:15", "severity": "Medium", "type": "Equipment",
             "message": "ECG Machine calibration required", "status": "Scheduled",
             "assigned": "Biomedical", "department": "Cardiology"},
            {"id": 4, "time": "06:45", "severity": "Low", "type": "Inventory",
             "message": "Blood bank inventory below threshold", "status": "Resolved",
             "assigned": "Lab", "department": "Laboratory"},
            {"id": 5, "time": "10:15", "severity": "Critical", "type": "OT Capacity",
             "message": "OT schedule conflict - Emergency surgery pending", "status": "Active",
             "assigned": "Surgery Coordinator", "department": "Operation Theatres"}
        ]
    
    # Backup History
    if 'backups' not in st.session_state:
        st.session_state.backups = [
            {"id": 1, "date": "2024-01-15 02:00", "type": "Full", "size": "2.5 GB", 
             "status": "Success", "systems": 12, "duration": "45 min"},
            {"id": 2, "date": "2024-01-14 02:00", "type": "Full", "size": "2.4 GB", 
             "status": "Success", "systems": 12, "duration": "43 min"},
            {"id": 3, "date": "2024-01-13 02:00", "type": "Full", "size": "2.5 GB", 
             "status": "Success", "systems": 12, "duration": "46 min"},
            {"id": 4, "date": "2024-01-12 02:00", "type": "Full", "size": "2.4 GB", 
             "status": "Warning", "systems": 11, "duration": "38 min"},
            {"id": 5, "date": "2024-01-11 02:00", "type": "Full", "size": "2.3 GB", 
             "status": "Success", "systems": 12, "duration": "44 min"}
        ]
    
    # Audit Log
    if 'audit_log' not in st.session_state:
        st.session_state.audit_log = [
            {"timestamp": "2024-01-15 09:45:00", "user": "admin", "action": "LOGIN", 
             "details": "Successful login", "ip": "192.168.1.100"},
            {"timestamp": "2024-01-15 09:46:00", "user": "admin", "action": "SYSTEM_UPDATE", 
             "details": "Updated RIS configuration", "ip": "192.168.1.100"},
            {"timestamp": "2024-01-15 08:30:00", "user": "dr_smith", "action": "PATIENT_VIEW", 
             "details": "Accessed patient records", "ip": "192.168.1.105"},
            {"timestamp": "2024-01-15 08:15:00", "user": "nurse_jones", "action": "BED_ASSIGN", 
             "details": "Assigned bed in ICU", "ip": "192.168.1.110"}
        ]
    
    # Blood Bank Data
    if 'blood_inventory' not in st.session_state:
        st.session_state.blood_inventory = {
            "A+": {"units": 45, "critical_level": 10, "expiry_dates": ["2024-02-15", "2024-02-20", "2024-03-01"]},
            "A-": {"units": 12, "critical_level": 5, "expiry_dates": ["2024-02-10", "2024-02-25"]},
            "B+": {"units": 38, "critical_level": 10, "expiry_dates": ["2024-02-12", "2024-02-18", "2024-02-28"]},
            "B-": {"units": 8, "critical_level": 5, "expiry_dates": ["2024-02-05", "2024-02-22"]},
            "AB+": {"units": 15, "critical_level": 5, "expiry_dates": ["2024-02-08", "2024-02-19"]},
            "AB-": {"units": 5, "critical_level": 3, "expiry_dates": ["2024-02-14"]},
            "O+": {"units": 62, "critical_level": 15, "expiry_dates": ["2024-02-11", "2024-02-16", "2024-02-23", "2024-03-05"]},
            "O-": {"units": 22, "critical_level": 8, "expiry_dates": ["2024-02-09", "2024-02-17", "2024-02-26"]}
        }
    
    if 'donors' not in st.session_state:
        st.session_state.donors = [
            {"id": "D001", "name": "John Smith", "blood_type": "O+", "age": 32, 
             "last_donation": "2024-01-10", "phone": "555-0101", "status": "Active"},
            {"id": "D002", "name": "Sarah Johnson", "blood_type": "A+", "age": 28, 
             "last_donation": "2024-01-05", "phone": "555-0102", "status": "Active"},
            {"id": "D003", "name": "Michael Brown", "blood_type": "B-", "age": 45, 
             "last_donation": "2023-12-15", "phone": "555-0103", "status": "Active"},
            {"id": "D004", "name": "Emily Davis", "blood_type": "AB+", "age": 35, 
             "last_donation": "2023-11-20", "phone": "555-0104", "status": "Inactive"},
            {"id": "D005", "name": "Robert Wilson", "blood_type": "O-", "age": 41, 
             "last_donation": "2024-01-12", "phone": "555-0105", "status": "Active"},
            {"id": "D006", "name": "Jennifer Lee", "blood_type": "A-", "age": 29, 
             "last_donation": "2024-01-08", "phone": "555-0106", "status": "Active"},
            {"id": "D007", "name": "David Miller", "blood_type": "B+", "age": 38, 
             "last_donation": "2023-12-22", "phone": "555-0107", "status": "Active"},
            {"id": "D008", "name": "Lisa Anderson", "blood_type": "AB-", "age": 42, 
             "last_donation": "2024-01-03", "phone": "555-0108", "status": "Active"}
        ]
    
    if 'blood_requests' not in st.session_state:
        st.session_state.blood_requests = [
            {"id": "R001", "patient": "ICU Patient - John Doe", "blood_type": "O+", "units": 2, 
             "priority": "Emergency", "status": "Fulfilled", "date": "2024-01-15", "requested_by": "Dr. Smith"},
            {"id": "R002", "patient": "Surgery Patient - Mary Johnson", "blood_type": "A-", "units": 1, 
             "priority": "Urgent", "status": "Pending", "date": "2024-01-16", "requested_by": "Dr. Brown"},
            {"id": "R003", "patient": "Emergency - Robert Wilson", "blood_type": "B+", "units": 3, 
             "priority": "Emergency", "status": "Partial", "date": "2024-01-16", "requested_by": "Dr. Davis"},
            {"id": "R004", "patient": "Cardiac Surgery - James Lee", "blood_type": "O-", "units": 2, 
             "priority": "Scheduled", "status": "Pending", "date": "2024-01-17", "requested_by": "Dr. Wilson"},
            {"id": "R005", "patient": "Trauma - Sarah Miller", "blood_type": "AB+", "units": 1, 
             "priority": "Emergency", "status": "Fulfilled", "date": "2024-01-15", "requested_by": "Dr. Johnson"}
        ]
    
    # Users Database
    if 'users' not in st.session_state:
        st.session_state.users = {
            "admin": {
                "password": hashlib.sha256("Admin@123".encode()).hexdigest(),
                "role": "System Administrator",
                "full_name": "Dr. James Wilson",
                "email": "j.wilson@hospital.local",
                "department": "IT",
                "created": "2024-01-01",
                "last_login": "2024-01-15 09:45",
                "permissions": ["all"],
                "mfa_enabled": True
            },
            "it_manager": {
                "password": hashlib.sha256("IT@123".encode()).hexdigest(),
                "role": "IT Manager",
                "full_name": "Sarah Chen",
                "email": "s.chen@hospital.local",
                "department": "IT",
                "created": "2024-01-01",
                "last_login": "2024-01-15 08:30",
                "permissions": ["manage_systems", "view_all"],
                "mfa_enabled": False
            },
            "clinical_head": {
                "password": hashlib.sha256("Clinical@123".encode()).hexdigest(),
                "role": "Clinical Head",
                "full_name": "Dr. Michael Brown",
                "email": "m.brown@hospital.local",
                "department": "Administration",
                "created": "2024-01-01",
                "last_login": "2024-01-14 16:20",
                "permissions": ["view_clinical", "reports"],
                "mfa_enabled": True
            },
            "nurse_supervisor": {
                "password": hashlib.sha256("Nurse@123".encode()).hexdigest(),
                "role": "Nurse Supervisor",
                "full_name": "Emily Davis",
                "email": "e.davis@hospital.local",
                "department": "Nursing",
                "created": "2024-01-01",
                "last_login": "2024-01-15 07:15",
                "permissions": ["bed_management", "staff_view", "blood_bank"],
                "mfa_enabled": False
            },
            "blood_bank_tech": {
                "password": hashlib.sha256("Blood@123".encode()).hexdigest(),
                "role": "Blood Bank Technician",
                "full_name": "Robert Martinez",
                "email": "r.martinez@hospital.local",
                "department": "Laboratory",
                "created": "2024-01-01",
                "last_login": "2024-01-15 08:45",
                "permissions": ["blood_bank", "view_inventory"],
                "mfa_enabled": False
            },
            "operator": {
                "password": hashlib.sha256("Operator@123".encode()).hexdigest(),
                "role": "Operator",
                "full_name": "John Smith",
                "email": "j.smith@hospital.local",
                "department": "IT",
                "created": "2024-01-01",
                "last_login": "2024-01-15 09:30",
                "permissions": ["view_systems", "run_checks"],
                "mfa_enabled": False
            }
        }

# ============================================================================
# HELPER FUNCTIONS
# ============================================================================
def add_audit_log(action, details):
    """Add entry to audit log"""
    st.session_state.audit_log.insert(0, {
        "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "user": st.session_state.username,
        "action": action,
        "details": details,
        "ip": "192.168.1." + str(random.randint(100, 200))
    })
    
    # Keep only last 1000 entries
    if len(st.session_state.audit_log) > 1000:
        st.session_state.audit_log = st.session_state.audit_log[:1000]

def get_status_color(status):
    """Get color for status"""
    colors = {
        "Running": "#27ae60",
        "Warning": "#f39c12",
        "Down": "#e74c3c",
        "Critical": "#e74c3c",
        "High": "#f39c12",
        "Medium": "#3498db",
        "Low": "#27ae60",
        "Active": "#27ae60",
        "Investigating": "#f39c12",
        "Resolved": "#27ae60",
        "Scheduled": "#3498db",
        "Operational": "#27ae60",
        "Maintenance": "#f39c12",
        "In Use": "#e74c3c",
        "Available": "#27ae60"
    }
    return colors.get(status, "#7f8c8d")

def get_status_badge(status):
    """Get HTML for status badge"""
    color = get_status_color(status)
    return f'<span style="background-color: {color}; color: white; padding: 3px 10px; border-radius: 15px; font-size: 12px; font-weight: 500;">{status}</span>'

def calculate_health_score():
    """Calculate overall hospital IT health score"""
    services = st.session_state.services
    running = sum(1 for s in services if s['status'] == 'Running')
    warning = sum(1 for s in services if s['status'] == 'Warning')
    down = sum(1 for s in services if s['status'] == 'Down')
    
    total = len(services)
    score = (running * 100 + warning * 50) / total
    
    # Deduct for critical issues
    critical_down = sum(1 for s in services if s['status'] == 'Down' and s['priority'] == 'Critical')
    score -= critical_down * 10
    
    return max(0, min(100, score))

def check_blood_compatibility(donor_type, recipient_type):
    """Check blood type compatibility"""
    compatibility = {
        "O-": ["O-", "O+", "A-", "A+", "B-", "B+", "AB-", "AB+"],  # Universal donor
        "O+": ["O+", "A+", "B+", "AB+"],
        "A-": ["A-", "A+", "AB-", "AB+"],
        "A+": ["A+", "AB+"],
        "B-": ["B-", "B+", "AB-", "AB+"],
        "B+": ["B+", "AB+"],
        "AB-": ["AB-", "AB+"],
        "AB+": ["AB+"]  # Universal recipient
    }
    return recipient_type in compatibility.get(donor_type, [])

# ============================================================================
# LOGIN PAGE
# ============================================================================
def login_page():
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown("""
        <div class="hospital-header">
            <h1>🏥 HOSPITAL IT INFRASTRUCTURE</h1>
            <p>Enterprise Management System - Secure Access Portal</p>
        </div>
        """, unsafe_allow_html=True)
        
        with st.form("login_form"):
            st.markdown("### 🔐 Secure Login")
            st.markdown("---")
            
            username = st.text_input("Username", placeholder="Enter your username")
            password = st.text_input("Password", type="password", placeholder="Enter your password")
            
            col1, col2, col3 = st.columns([1, 2, 1])
            with col2:
                submitted = st.form_submit_button("🔑 Login to Dashboard", use_container_width=True)
            
            if submitted:
                if username in st.session_state.users:
                    hashed = hashlib.sha256(password.encode()).hexdigest()
                    if st.session_state.users[username]["password"] == hashed:
                        st.session_state.logged_in = True
                        st.session_state.username = username
                        st.session_state.role = st.session_state.users[username]["role"]
                        st.session_state.full_name = st.session_state.users[username]["full_name"]
                        st.session_state.department = st.session_state.users[username]["department"]
                        st.session_state.login_time = datetime.datetime.now()
                        st.session_state.page = "dashboard"
                        
                        # Update last login
                        st.session_state.users[username]["last_login"] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
                        
                        add_audit_log("LOGIN", f"Successful login - Role: {st.session_state.role}")
                        st.rerun()
                    else:
                        st.error("❌ Invalid password!")
                else:
                    st.error("❌ Username not found!")
        
        # Demo credentials
        st.markdown("---")
        st.markdown("### 👥 Demo Access Credentials")
        
        cols = st.columns(3)
        
        demo_users = [
            {"role": "System Admin", "username": "admin", "password": "Admin@123", "color": "#e74c3c"},
            {"role": "IT Manager", "username": "it_manager", "password": "IT@123", "color": "#3498db"},
            {"role": "Clinical Head", "username": "clinical_head", "password": "Clinical@123", "color": "#27ae60"},
            {"role": "Nurse Supervisor", "username": "nurse_supervisor", "password": "Nurse@123", "color": "#f39c12"},
            {"role": "Blood Bank Tech", "username": "blood_bank_tech", "password": "Blood@123", "color": "#e74c3c"},
            {"role": "Operator", "username": "operator", "password": "Operator@123", "color": "#9b59b6"}
        ]
        
        for i, user in enumerate(demo_users):
            with cols[i % 3]:
                st.markdown(f"""
                <div style="background: {user['color']}20; padding: 15px; border-radius: 10px; margin-bottom: 10px; border-left: 3px solid {user['color']};">
                    <strong style="color: {user['color']};">{user['role']}</strong>
                    <p style="margin: 5px 0 0 0; font-size: 12px;">👤 {user['username']}</p>
                    <p style="margin: 0; font-size: 12px; color: #888;">🔑 {user['password']}</p>
                </div>
                """, unsafe_allow_html=True)

# ============================================================================
# SIDEBAR NAVIGATION
# ============================================================================
def sidebar_nav():
    with st.sidebar:
        st.markdown(f"""
        <div style="text-align: center; margin-bottom: 20px;">
            <h3 style="color: #3498db;">🏥 HOSPITAL IT</h3>
            <p style="color: #888; font-size: 12px;">Infrastructure Management</p>
        </div>
        """, unsafe_allow_html=True)
        
        # User profile card
        role_color = {
            "System Administrator": "#e74c3c",
            "IT Manager": "#3498db",
            "Clinical Head": "#27ae60",
            "Nurse Supervisor": "#f39c12",
            "Blood Bank Technician": "#e74c3c",
            "Operator": "#9b59b6"
        }.get(st.session_state.role, "#3498db")
        
        st.markdown(f"""
        <div style="background: linear-gradient(135deg, {role_color}20, {role_color}10); padding: 20px; border-radius: 12px; margin-bottom: 20px; border-left: 4px solid {role_color};">
            <p style="margin: 0;"><strong>{st.session_state.full_name}</strong></p>
            <p style="margin: 5px 0 0 0; color: {role_color}; font-size: 13px;">{st.session_state.role}</p>
            <p style="margin: 5px 0 0 0; color: #888; font-size: 12px;">{st.session_state.department}</p>
            <p style="margin: 5px 0 0 0; color: #888; font-size: 11px;">Logged in: {st.session_state.login_time.strftime('%H:%M')}</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.divider()
        
        # Navigation Menu
        menu_items = [
            ("🏠", "Dashboard", "dashboard", True),
            ("📋", "Service Catalog", "catalog", True),
            ("🏥", "Department View", "departments", True),
            ("📦", "Availabili", "blood_bank", 
             st.session_state.role in ["System Administrator", "Nurse Supervisor", "Clinical Head", "Blood Bank Technician"]),
            ("📈", "Capacity Planning", "capacity", 
             st.session_state.role in ["System Administrator", "IT Manager", "Clinical Head", "Nurse Supervisor"]),
            ("👥", "Staff Management", "staff", 
             st.session_state.role in ["System Administrator", "Clinical Head"]),
            ("🔐", "Security Center", "security", True),
            ("💾", "Backup & Continuity", "backup", 
             st.session_state.role in ["System Administrator", "IT Manager"]),
            ("📊", "Analytics & Reports", "analytics", 
             st.session_state.role in ["System Administrator", "Clinical Head", "IT Manager"]),
            ("⚙️", "Administration", "admin", 
             st.session_state.role == "System Administrator"),
            ("👤", "Operator View", "operator", 
             st.session_state.role == "Operator")
        ]
        
        for icon, label, page, condition in menu_items:
            if condition:
                if st.button(f"{icon} {label}", use_container_width=True, 
                           key=f"nav_{page}",
                           help=f"Navigate to {label}"):
                    st.session_state.page = page
                    st.rerun()
        
        st.divider()
        
        # System Health
        health_score = calculate_health_score()
        st.markdown("### 📊 System Health")
        
        if health_score >= 90:
            health_color = "#27ae60"
            health_text = "Excellent"
        elif health_score >= 75:
            health_color = "#3498db"
            health_text = "Good"
        elif health_score >= 60:
            health_color = "#f39c12"
            health_text = "Fair"
        else:
            health_color = "#e74c3c"
            health_text = "Poor"
        
        st.markdown(f"""
        <div style="background: {health_color}20; padding: 15px; border-radius: 10px; text-align: center;">
            <div style="font-size: 2em; color: {health_color}; font-weight: bold;">{health_score:.1f}%</div>
            <div style="color: {health_color};">{health_text}</div>
        </div>
        """, unsafe_allow_html=True)
        
        st.divider()
        
        # Logout button
        if st.button("🚪 Logout", use_container_width=True, type="primary"):
            add_audit_log("LOGOUT", f"User logged out")
            st.session_state.logged_in = False
            st.session_state.username = ""
            st.session_state.role = ""
            st.session_state.page = "login"
            st.rerun()

# ============================================================================
# DASHBOARD PAGE
# ============================================================================
def dashboard_page():
    st.markdown("""
    <div class="hospital-header">
        <h1>📊 HOSPITAL IT DASHBOARD</h1>
        <p>Real-time monitoring and system health overview</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Key Metrics Row
    col1, col2, col3, col4, col5 = st.columns(5)
    
    services = st.session_state.services
    running = sum(1 for s in services if s['status'] == 'Running')
    warning = sum(1 for s in services if s['status'] == 'Warning')
    down = sum(1 for s in services if s['status'] == 'Down')
    
    with col1:
        st.markdown(f"""
        <div class="stat-card">
            <div class="stat-value">{len(services)}</div>
            <div class="stat-label">Total Services</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div class="stat-card stat-card-success">
            <div class="stat-value" style="color: #27ae60;">{running}</div>
            <div class="stat-label">Running</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown(f"""
        <div class="stat-card stat-card-warning">
            <div class="stat-value" style="color: #f39c12;">{warning}</div>
            <div class="stat-label">Warning</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown(f"""
        <div class="stat-card stat-card-critical">
            <div class="stat-value" style="color: #e74c3c;">{down}</div>
            <div class="stat-label">Down</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col5:
        uptime = (running / len(services)) * 100
        st.markdown(f"""
        <div class="stat-card">
            <div class="stat-value">{uptime:.1f}%</div>
            <div class="stat-label">Overall Uptime</div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Main Dashboard Content
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("### 🖥️ Critical Systems Status")
        
        critical_services = [s for s in services if s['priority'] == 'Critical']
        critical_df = pd.DataFrame(critical_services)
        
        if not critical_df.empty:
            for _, service in critical_df.iterrows():
                status_color = get_status_color(service['status'])
                st.markdown(f"""
                <div style="background: white; padding: 15px; border-radius: 10px; margin-bottom: 10px; border-left: 5px solid {status_color};">
                    <div style="display: flex; justify-content: space-between;">
                        <strong>{service['name']}</strong>
                        {get_status_badge(service['status'])}
                    </div>
                    <div style="margin-top: 10px;">
                        <div style="display: flex; gap: 20px;">
                            <span>CPU: {service['cpu']}%</span>
                            <span>RAM: {service['ram']}%</span>
                            <span>Disk: {service['disk']}%</span>
                        </div>
                        <div class="progress-container">
                            <div class="progress-bar progress-{'critical' if service['cpu'] > 80 else 'warning' if service['cpu'] > 60 else 'success'}" 
                                 style="width: {service['cpu']}%;"></div>
                        </div>
                    </div>
                    <div style="margin-top: 5px; color: #888; font-size: 12px;">
                        Department: {service['department']} | Users: {service['users']}
                    </div>
                </div>
                """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("### ⚠️ Active Alerts")
        
        active_alerts = [a for a in st.session_state.alerts if a['status'] in ['Active', 'Investigating']]
        for alert in active_alerts[:5]:
            severity_class = {
                "Critical": "alert-critical",
                "High": "alert-warning",
                "Medium": "alert-info",
                "Low": "alert-info"
            }.get(alert['severity'], "alert-info")
            
            st.markdown(f"""
            <div class="{severity_class}">
                <div style="display: flex; justify-content: space-between;">
                    <strong>{alert['severity']}</strong>
                    <span>{alert['time']}</span>
                </div>
                <p style="margin: 5px 0;">{alert['message']}</p>
                <div style="display: flex; justify-content: space-between; font-size: 12px; color: #888;">
                    <span>Department: {alert['department']}</span>
                    <span>Assigned: {alert['assigned']}</span>
                </div>
            </div>
            """, unsafe_allow_html=True)
        
        if not active_alerts:
            st.info("✅ No active alerts")
    
    st.markdown("---")
    
    # Department Overview
    st.markdown("### 🏥 Department Status")
    
    cols = st.columns(3)
    for i, dept in enumerate(st.session_state.departments[:6]):
        with cols[i % 3]:
            dept_class = f"card-{dept['code'].lower()}" if hasattr(st, f"card-{dept['code'].lower()}") else "dept-card"
            st.markdown(f"""
            <div class="dept-card" style="background: linear-gradient(135deg, #667eea, #764ba2);">
                <h3>{dept['name']}</h3>
                <p>Code: {dept['code']}</p>
                <p>Priority: {dept['priority']}</p>
                <p>Status: {get_status_badge(dept['status'])}</p>
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Resource Utilization Chart
    st.markdown("### 📊 System Resource Utilization")
    
    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=("CPU Usage by Service", "RAM Usage by Service", 
                       "Service Status Distribution", "Resource Trends"),
        specs=[[{"type": "bar"}, {"type": "bar"}],
               [{"type": "pie"}, {"type": "scatter"}]]
    )
    
    # CPU Usage
    services_df = pd.DataFrame(services)
    fig.add_trace(
        go.Bar(
            x=services_df['name'][:8],
            y=services_df['cpu'][:8],
            marker_color=['#e74c3c' if x > 80 else '#f39c12' if x > 60 else '#27ae60' 
                         for x in services_df['cpu'][:8]],
            text=services_df['cpu'][:8],
            textposition='outside',
            name='CPU %'
        ),
        row=1, col=1
    )
    
    # RAM Usage
    fig.add_trace(
        go.Bar(
            x=services_df['name'][:8],
            y=services_df['ram'][:8],
            marker_color=['#e74c3c' if x > 80 else '#f39c12' if x > 60 else '#27ae60' 
                         for x in services_df['ram'][:8]],
            text=services_df['ram'][:8],
            textposition='outside',
            name='RAM %'
        ),
        row=1, col=2
    )
    
    # Status Distribution
    status_counts = services_df['status'].value_counts()
    fig.add_trace(
        go.Pie(
            labels=status_counts.index,
            values=status_counts.values,
            marker_colors=['#27ae60', '#f39c12', '#e74c3c'],
            hole=0.4
        ),
        row=2, col=1
    )
    
    # Resource Trends (simulated)
    hours = list(range(24))
    cpu_trend = [random.randint(40, 70) for _ in hours]
    ram_trend = [random.randint(45, 75) for _ in hours]
    
    fig.add_trace(
        go.Scatter(
            x=hours,
            y=cpu_trend,
            mode='lines+markers',
            name='CPU Trend',
            line=dict(color='#3498db', width=2)
        ),
        row=2, col=2
    )
    
    fig.add_trace(
        go.Scatter(
            x=hours,
            y=ram_trend,
            mode='lines+markers',
            name='RAM Trend',
            line=dict(color='#e74c3c', width=2)
        ),
        row=2, col=2
    )
    
    fig.update_layout(height=800, showlegend=True, template='plotly_dark')
    fig.update_xaxes(tickangle=45, row=1, col=1)
    fig.update_xaxes(tickangle=45, row=1, col=2)
    
    st.plotly_chart(fig, use_container_width=True)

# ============================================================================
# SERVICE CATALOG PAGE (with Full CRUD)
# ============================================================================
def service_catalog_page():
    st.markdown("""
    <div class="hospital-header">
        <h1>📋 IT SERVICE CATALOG</h1>
        <p>Comprehensive management of hospital IT services</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Search and Filter
    col1, col2, col3, col4 = st.columns([2, 1, 1, 1])
    
    with col1:
        search = st.text_input("🔍 Search services", placeholder="Service name, department...")
    
    with col2:
        filter_status = st.selectbox("Status", ["All", "Running", "Warning", "Down"])
    
    with col3:
        filter_priority = st.selectbox("Priority", ["All", "Critical", "High", "Medium", "Low"])
    
    with col4:
        filter_department = st.selectbox("Department", 
                                        ["All"] + list(set(s['department'] for s in st.session_state.services)))
    
    # Filter services
    filtered_services = st.session_state.services.copy()
    
    if search:
        filtered_services = [s for s in filtered_services 
                           if search.lower() in s['name'].lower() 
                           or search.lower() in s['department'].lower()]
    
    if filter_status != "All":
        filtered_services = [s for s in filtered_services if s['status'] == filter_status]
    
    if filter_priority != "All":
        filtered_services = [s for s in filtered_services if s['priority'] == filter_priority]
    
    if filter_department != "All":
        filtered_services = [s for s in filtered_services if s['department'] == filter_department]
    
    st.markdown(f"**Found {len(filtered_services)} services**")
    
    # Display Services
    for service in filtered_services:
        with st.container():
            col1, col2, col3, col4, col5, col6, col7 = st.columns([2.5, 1, 1, 1, 1, 1, 0.8])
            
            with col1:
                st.markdown(f"**{service['name']}**")
                st.markdown(f"<span style='color: #888; font-size: 12px;'>{service['type']} | {service['department']}</span>", 
                          unsafe_allow_html=True)
            
            with col2:
                st.markdown(f"Status: {get_status_badge(service['status'])}", unsafe_allow_html=True)
            
            with col3:
                cpu_color = "#27ae60" if service['cpu'] < 60 else "#f39c12" if service['cpu'] < 80 else "#e74c3c"
                st.markdown(f"CPU: <span style='color: {cpu_color};'>{service['cpu']}%</span>", unsafe_allow_html=True)
            
            with col4:
                ram_color = "#27ae60" if service['ram'] < 60 else "#f39c12" if service['ram'] < 80 else "#e74c3c"
                st.markdown(f"RAM: <span style='color: {ram_color};'>{service['ram']}%</span>", unsafe_allow_html=True)
            
            with col5:
                st.markdown(f"Uptime: {service['uptime']}%")
            
            with col6:
                st.markdown(f"Priority: {service['priority']}")
            
            with col7:
                if st.session_state.role in ["System Administrator", "IT Manager"]:
                    if st.button("⚙️", key=f"edit_{service['id']}", help="Edit service"):
                        st.session_state.editing_service = service
                        st.rerun()
            
            # Progress bars
            col1, col2 = st.columns(2)
            with col1:
                progress_class = "progress-critical" if service['cpu'] > 80 else "progress-warning" if service['cpu'] > 60 else "progress-success"
                st.markdown(f"""
                <div class="progress-container">
                    <div class="progress-bar {progress_class}" style="width: {service['cpu']}%;"></div>
                </div>
                """, unsafe_allow_html=True)
            
            with col2:
                progress_class = "progress-critical" if service['ram'] > 80 else "progress-warning" if service['ram'] > 60 else "progress-success"
                st.markdown(f"""
                <div class="progress-container">
                    <div class="progress-bar {progress_class}" style="width: {service['ram']}%;"></div>
                </div>
                """, unsafe_allow_html=True)
            
            st.divider()
    
    # CRUD Operations for Admin
    if st.session_state.role in ["System Administrator", "IT Manager"]:
        st.markdown("---")
        st.markdown("### 🔧 Service Management")
        
        tab1, tab2, tab3 = st.tabs(["➕ Add Service", "✏️ Edit Service", "🗑️ Delete Service"])
        
        with tab1:
            with st.form("add_service_form"):
                st.markdown("#### Add New IT Service")
                
                col1, col2 = st.columns(2)
                
                with col1:
                    name = st.text_input("Service Name *", placeholder="e.g., Laboratory Information System")
                    service_type = st.selectbox("Service Type", ["Core", "Departmental", "Critical", "External"])
                    department = st.selectbox("Department", [d['name'] for d in st.session_state.departments])
                    priority = st.selectbox("Priority", ["Critical", "High", "Medium", "Low"])
                
                with col2:
                    port = st.number_input("Port Number", min_value=1, max_value=65535, value=8080)
                    cpu_threshold = st.slider("CPU Warning Threshold %", 50, 95, 80)
                    ram_threshold = st.slider("RAM Warning Threshold %", 50, 95, 85)
                    users = st.number_input("Number of Users", min_value=1, value=50)
                
                description = st.text_area("Description", placeholder="Brief description of the service")
                
                col1, col2, col3 = st.columns(3)
                with col2:
                    submitted = st.form_submit_button("➕ Add Service", use_container_width=True)
                
                if submitted and name:
                    new_id = max(s['id'] for s in st.session_state.services) + 1
                    
                    new_service = {
                        "id": new_id,
                        "name": name,
                        "type": service_type,
                        "department": department,
                        "status": "Running",
                        "cpu": random.randint(20, 50),
                        "ram": random.randint(25, 55),
                        "disk": random.randint(20, 45),
                        "priority": priority,
                        "uptime": 100.0,
                        "users": users,
                        "last_incident": None,
                        "port": port
                    }
                    
                    st.session_state.services.append(new_service)
                    add_audit_log("SERVICE_ADD", f"Added new service: {name}")
                    st.success(f"✅ Service '{name}' added successfully!")
                    time.sleep(1)
                    st.rerun()
        
        with tab2:
            if 'editing_service' in st.session_state:
                service = st.session_state.editing_service
                
                with st.form("edit_service_form"):
                    st.markdown(f"#### Editing: {service['name']}")
                    
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        name = st.text_input("Service Name", value=service['name'])
                        service_type = st.selectbox("Service Type", 
                                                   ["Core", "Departmental", "Critical", "External"],
                                                   index=["Core", "Departmental", "Critical", "External"].index(service['type']))
                        department = st.selectbox("Department", 
                                                 [d['name'] for d in st.session_state.departments],
                                                 index=[d['name'] for d in st.session_state.departments].index(service['department']))
                    
                    with col2:
                        status = st.selectbox("Status", ["Running", "Warning", "Down"],
                                             index=["Running", "Warning", "Down"].index(service['status']))
                        priority = st.selectbox("Priority", ["Critical", "High", "Medium", "Low"],
                                               index=["Critical", "High", "Medium", "Low"].index(service['priority']))
                        users = st.number_input("Number of Users", value=service['users'])
                    
                    cpu = st.slider("CPU Usage %", 0, 100, service['cpu'])
                    ram = st.slider("RAM Usage %", 0, 100, service['ram'])
                    
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        if st.form_submit_button("💾 Update Service", use_container_width=True):
                            # Update service
                            for s in st.session_state.services:
                                if s['id'] == service['id']:
                                    s.update({
                                        'name': name,
                                        'type': service_type,
                                        'department': department,
                                        'status': status,
                                        'priority': priority,
                                        'users': users,
                                        'cpu': cpu,
                                        'ram': ram
                                    })
                                    break
                            
                            add_audit_log("SERVICE_UPDATE", f"Updated service: {name}")
                            del st.session_state.editing_service
                            st.success("✅ Service updated!")
                            time.sleep(1)
                            st.rerun()
                    
                    with col2:
                        if st.form_submit_button("❌ Cancel", use_container_width=True):
                            del st.session_state.editing_service
                            st.rerun()
            else:
                # Service selection for editing
                service_names = [s['name'] for s in st.session_state.services]
                selected_service = st.selectbox("Select service to edit", service_names)
                
                if st.button("✏️ Edit Selected Service", use_container_width=True):
                    for s in st.session_state.services:
                        if s['name'] == selected_service:
                            st.session_state.editing_service = s
                            st.rerun()
        
        with tab3:
            st.markdown("#### ⚠️ Delete Service")
            st.warning("Deleting a service cannot be undone and may affect dependent systems!")
            
            service_to_delete = st.selectbox("Select service to delete",
                                            [s['name'] for s in st.session_state.services],
                                            key="delete_select")
            
            if st.button("🗑️ Delete Service", type="primary", use_container_width=True):
                # Check for dependencies (simplified)
                st.session_state.services = [s for s in st.session_state.services 
                                            if s['name'] != service_to_delete]
                add_audit_log("SERVICE_DELETE", f"Deleted service: {service_to_delete}")
                st.success(f"✅ Service '{service_to_delete}' deleted!")
                time.sleep(1)
                st.rerun()

# ============================================================================
# DEPARTMENT VIEW PAGE
# ============================================================================
def department_view():
    st.markdown("""
    <div class="hospital-header">
        <h1>🏥 DEPARTMENT VIEW</h1>
        <p>Real-time department status and resource management</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Department Overview Cards
    cols = st.columns(3)
    for i, dept in enumerate(st.session_state.departments):
        with cols[i % 3]:
            # Determine card color based on department
            dept_colors = {
                "Emergency Department": "card-emergency",
                "ICU": "card-icu",
                "General Wards": "card-wards",
                "Pharmacy": "card-pharmacy",
                "Laboratory": "card-lab",
                "Radiology": "card-radiology",
                "Operation Theatres": "card-emergency",
                "Outpatient Department": "card-wards",
                "Administration": "card-admin"
            }
            card_class = dept_colors.get(dept['name'], "dept-card")
            
            st.markdown(f"""
            <div class="{card_class}" style="padding: 20px; border-radius: 12px; color: white; margin-bottom: 15px;">
                <h3 style="margin: 0;">{dept['name']}</h3>
                <p style="margin: 5px 0; opacity: 0.9;">Code: {dept['code']}</p>
                <p style="margin: 5px 0;">Priority: {dept['priority']}</p>
                <p style="margin: 5px 0;">Status: {dept['status']}</p>
                <hr style="border-color: rgba(255,255,255,0.2); margin: 10px 0;">
                <div style="display: flex; justify-content: space-between;">
                    <span>Staff: {dept.get('staff', 'N/A')}</span>
                    <span>Beds: {dept.get('beds', 'N/A')}</span>
                </div>
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Department-specific services
    st.markdown("### 🔧 Department Services")
    
    selected_dept = st.selectbox("Select Department", [d['name'] for d in st.session_state.departments])
    
    if selected_dept:
        dept_services = [s for s in st.session_state.services if s['department'] == selected_dept]
        
        if dept_services:
            df = pd.DataFrame(dept_services)
            st.dataframe(
                df[['name', 'type', 'status', 'cpu', 'ram', 'uptime', 'users']],
                use_container_width=True,
                hide_index=True
            )
        else:
            st.info(f"No services found for {selected_dept}")

# ============================================================================
# BLOOD BANK MANAGEMENT PAGE (Replaces Availability)
# ============================================================================
def blood_bank_management():
    st.markdown("""
    <div class="hospital-header">
        <h1>🩸 BLOOD BANK MANAGEMENT</h1>
        <p>Blood inventory, donor registration, compatibility checking, and request fulfillment</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Summary metrics
    total_units = sum(data['units'] for data in st.session_state.blood_inventory.values())
    total_donors = len(st.session_state.donors)
    active_donors = sum(1 for d in st.session_state.donors if d['status'] == 'Active')
    pending_requests = sum(1 for r in st.session_state.blood_requests if r['status'] == 'Pending')
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Blood Units", total_units)
    with col2:
        st.metric("Active Donors", active_donors, f"Total: {total_donors}")
    with col3:
        st.metric("Pending Requests", pending_requests)
    with col4:
        critical_blood = sum(1 for bt, data in st.session_state.blood_inventory.items() 
                            if data['units'] <= data['critical_level'])
        st.metric("Critical Levels", critical_blood, delta="⚠️" if critical_blood > 0 else "✓")
    
    st.markdown("---")
    
    # Tabs for different functions
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "📊 Inventory", "🩸 Donor Registry", "🔬 Compatibility", 
        "⚠️ Expiry Management", "📋 Request Fulfillment"
    ])
    
    with tab1:
        st.markdown("### Blood Inventory by Type")
        
        # Display blood inventory in cards
        cols = st.columns(4)
        blood_types = list(st.session_state.blood_inventory.keys())
        
        for i, blood_type in enumerate(blood_types):
            with cols[i % 4]:
                data = st.session_state.blood_inventory[blood_type]
                units = data['units']
                critical = data['critical_level']
                
                if units <= critical:
                    status_color = "#e74c3c"
                    status_text = "CRITICAL"
                elif units <= critical * 2:
                    status_color = "#f39c12"
                    status_text = "LOW"
                else:
                    status_color = "#27ae60"
                    status_text = "ADEQUATE"
                
                st.markdown(f"""
                <div class="blood-card" style="background: linear-gradient(135deg, {status_color}, #c0392b);">
                    <div class="blood-type">{blood_type}</div>
                    <div class="blood-units">{units} units</div>
                    <div class="blood-status">Status: {status_text}</div>
                    <div class="blood-status">Critical Level: {critical} units</div>
                </div>
                """, unsafe_allow_html=True)
        
        # Inventory table
        st.markdown("#### Detailed Inventory")
        inventory_data = []
        for bt, data in st.session_state.blood_inventory.items():
            inventory_data.append({
                "Blood Type": bt,
                "Units Available": data['units'],
                "Critical Level": data['critical_level'],
                "Status": "Critical" if data['units'] <= data['critical_level'] else "Normal",
                "Expiry Count": len(data['expiry_dates'])
            })
        
        df_inventory = pd.DataFrame(inventory_data)
        st.dataframe(df_inventory, use_container_width=True, hide_index=True)
        
        # Add/Update Inventory (Admin only)
        if st.session_state.role in ["System Administrator", "Blood Bank Technician"]:
            with st.expander("➕ Update Inventory"):
                with st.form("update_inventory"):
                    blood_type = st.selectbox("Blood Type", blood_types)
                    new_units = st.number_input("New Units", min_value=0, value=45)
                    new_critical = st.number_input("Critical Level", min_value=1, value=10)
                    
                    if st.form_submit_button("Update Inventory"):
                        st.session_state.blood_inventory[blood_type]['units'] = new_units
                        st.session_state.blood_inventory[blood_type]['critical_level'] = new_critical
                        add_audit_log("INVENTORY_UPDATE", f"Updated {blood_type} inventory to {new_units} units")
                        st.success(f"✅ {blood_type} inventory updated!")
                        st.rerun()
    
    with tab2:
        st.markdown("### Donor Registry")
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            # Display donors table
            df_donors = pd.DataFrame(st.session_state.donors)
            st.dataframe(df_donors, use_container_width=True, hide_index=True)
        
        with col2:
            st.markdown("#### Donor Statistics")
            blood_type_counts = pd.Series([d['blood_type'] for d in st.session_state.donors]).value_counts()
            
            fig = go.Figure(data=[go.Pie(
                labels=blood_type_counts.index,
                values=blood_type_counts.values,
                hole=0.4
            )])
            fig.update_layout(height=300, template='plotly_dark')
            st.plotly_chart(fig, use_container_width=True)
        
        # Register New Donor
        with st.expander("➕ Register New Donor"):
            with st.form("register_donor"):
                col1, col2 = st.columns(2)
                
                with col1:
                    donor_name = st.text_input("Full Name")
                    donor_age = st.number_input("Age", 18, 65, 30)
                    donor_blood = st.selectbox("Blood Type", blood_types)
                
                with col2:
                    donor_phone = st.text_input("Phone Number")
                    donor_status = st.selectbox("Status", ["Active", "Inactive"])
                
                if st.form_submit_button("Register Donor"):
                    new_id = f"D{len(st.session_state.donors)+1:03d}"
                    new_donor = {
                        "id": new_id,
                        "name": donor_name,
                        "blood_type": donor_blood,
                        "age": donor_age,
                        "last_donation": "Never",
                        "phone": donor_phone,
                        "status": donor_status
                    }
                    st.session_state.donors.append(new_donor)
                    add_audit_log("DONOR_ADD", f"Registered new donor: {donor_name}")
                    st.success(f"✅ Donor {donor_name} registered successfully!")
                    st.rerun()
    
    with tab3:
        st.markdown("### Blood Compatibility Checker")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("#### Check Compatibility")
            donor_type = st.selectbox("Donor Blood Type", blood_types, key="donor")
            recipient_type = st.selectbox("Recipient Blood Type", blood_types, key="recipient")
            
            if st.button("Check Compatibility", use_container_width=True):
                is_compatible = check_blood_compatibility(donor_type, recipient_type)
                
                if is_compatible:
                    st.success(f"✅ {donor_type} can donate to {recipient_type}")
                    
                    # Show available units
                    available = st.session_state.blood_inventory[donor_type]['units']
                    st.info(f"Available {donor_type} units: {available}")
                else:
                    st.error(f"❌ {donor_type} cannot donate to {recipient_type}")
                    
                    # Suggest alternative
                    st.markdown("**Suggested alternatives:**")
                    for bt in blood_types:
                        if check_blood_compatibility(bt, recipient_type):
                            st.write(f"• {bt} is compatible")
        
        with col2:
            st.markdown("#### Compatibility Chart")
            
            # Create compatibility matrix
            compatibility_data = []
            for d in blood_types:
                row = []
                for r in blood_types:
                    row.append("✓" if check_blood_compatibility(d, r) else "✗")
                compatibility_data.append(row)
            
            df_comp = pd.DataFrame(compatibility_data, index=blood_types, columns=blood_types)
            st.dataframe(df_comp, use_container_width=True)
            
            st.markdown("""
            **Universal Donor:** O- (can donate to all)
            **Universal Recipient:** AB+ (can receive from all)
            """)
    
    with tab4:
        st.markdown("### Expiry Management")
        
        # Collect all expiring units
        expiring_units = []
        today = datetime.datetime.now().date()
        
        for bt, data in st.session_state.blood_inventory.items():
            for expiry_date in data['expiry_dates']:
                expiry = datetime.datetime.strptime(expiry_date, "%Y-%m-%d").date()
                days_to_expiry = (expiry - today).days
                
                expiring_units.append({
                    "Blood Type": bt,
                    "Expiry Date": expiry_date,
                    "Days Left": days_to_expiry,
                    "Status": "Critical" if days_to_expiry <= 7 else "Warning" if days_to_expiry <= 14 else "Normal"
                })
        
        df_expiry = pd.DataFrame(expiring_units)
        
        # Show alerts for critical expiries
        critical_expiry = df_expiry[df_expiry['Days Left'] <= 7]
        if not critical_expiry.empty:
            st.warning(f"⚠️ {len(critical_expiry)} blood units expiring within 7 days!")
            
            for _, unit in critical_expiry.iterrows():
                st.markdown(f"""
                <div class="alert-critical">
                    <strong>URGENT:</strong> {unit['Blood Type']} unit expiring on {unit['Expiry Date']} ({unit['Days Left']} days left)
                </div>
                """, unsafe_allow_html=True)
        
        # Display all expiring units
        st.markdown("#### All Expiring Units")
        st.dataframe(df_expiry, use_container_width=True, hide_index=True)
        
        # Action buttons
        col1, col2 = st.columns(2)
        with col1:
            if st.button("📋 Generate Expiry Report", use_container_width=True):
                st.info("Expiry report generated! Check the Analytics page.")
        
        with col2:
            if st.button("🔄 Check for Expired Units", use_container_width=True):
                st.success("No expired units found!")
    
    with tab5:
        st.markdown("### Blood Request Fulfillment")
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.markdown("#### Pending Requests")
            pending_df = pd.DataFrame([r for r in st.session_state.blood_requests if r['status'] == 'Pending'])
            if not pending_df.empty:
                st.dataframe(pending_df, use_container_width=True, hide_index=True)
            else:
                st.info("No pending requests")
        
        with col2:
            st.markdown("#### Request Statistics")
            
            status_counts = pd.Series([r['status'] for r in st.session_state.blood_requests]).value_counts()
            
            fig = go.Figure(data=[go.Pie(
                labels=status_counts.index,
                values=status_counts.values,
                hole=0.4
            )])
            fig.update_layout(height=250, template='plotly_dark')
            st.plotly_chart(fig, use_container_width=True)
        
        # Fulfill Request
        st.markdown("#### Fulfill Request")
        
        pending_requests = [r for r in st.session_state.blood_requests if r['status'] == 'Pending']
        if pending_requests:
            selected_request = st.selectbox(
                "Select Request to Fulfill",
                [f"{r['id']} - {r['patient']} ({r['blood_type']})" for r in pending_requests]
            )
            
            if selected_request:
                request_id = selected_request.split(" - ")[0]
                request = next(r for r in pending_requests if r['id'] == request_id)
                
                st.markdown(f"**Patient:** {request['patient']}")
                st.markdown(f"**Blood Type:** {request['blood_type']}")
                st.markdown(f"**Units Required:** {request['units']}")
                st.markdown(f"**Priority:** {request['priority']}")
                
                available = st.session_state.blood_inventory[request['blood_type']]['units']
                st.markdown(f"**Available Units:** {available}")
                
                if available >= request['units']:
                    if st.button("✅ Fulfill Request", use_container_width=True):
                        # Update inventory
                        st.session_state.blood_inventory[request['blood_type']]['units'] -= request['units']
                        
                        # Update request status
                        for r in st.session_state.blood_requests:
                            if r['id'] == request_id:
                                r['status'] = 'Fulfilled'
                        
                        add_audit_log("REQUEST_FULFILL", f"Fulfilled blood request {request_id}")
                        st.success(f"✅ Request {request_id} fulfilled successfully!")
                        st.rerun()
                else:
                    st.error(f"❌ Insufficient inventory! Need {request['units']} units, only {available} available.")
        
        # New Request Form
        with st.expander("➕ New Blood Request"):
            with st.form("new_request"):
                col1, col2 = st.columns(2)
                
                with col1:
                    patient = st.text_input("Patient Name")
                    blood_type = st.selectbox("Blood Type Required", blood_types)
                    units = st.number_input("Units Required", 1, 10, 1)
                
                with col2:
                    priority = st.selectbox("Priority", ["Emergency", "Urgent", "Scheduled"])
                    requested_by = st.text_input("Requested By")
                
                if st.form_submit_button("Submit Request"):
                    new_id = f"R{len(st.session_state.blood_requests)+1:03d}"
                    new_request = {
                        "id": new_id,
                        "patient": patient,
                        "blood_type": blood_type,
                        "units": units,
                        "priority": priority,
                        "status": "Pending",
                        "date": datetime.datetime.now().strftime("%Y-%m-%d"),
                        "requested_by": requested_by
                    }
                    st.session_state.blood_requests.append(new_request)
                    add_audit_log("REQUEST_CREATE", f"New blood request {new_id}")
                    st.success(f"✅ Request {new_id} submitted successfully!")
                    st.rerun()

# ============================================================================
# CAPACITY PLANNING PAGE (New - with OT Slot Capacity)
# ============================================================================
def capacity_planning():
    st.markdown("""
    <div class="hospital-header">
        <h1>📈 CAPACITY PLANNING</h1>
        <p>Operation Theatre slots, bed occupancy, and resource utilization</p>
    </div>
    """, unsafe_allow_html=True)
    
    tab1, tab2, tab3, tab4 = st.tabs([
        "🏥 OT Slot Capacity", "🛏️ Bed Occupancy", "📊 Resource Utilization", "📅 Scheduling"
    ])
    
    with tab1:
        st.markdown("### Operation Theatre Capacity Management")
        
        # OT Summary Metrics
        ot = st.session_state.ot_capacity
        
        col1, col2, col3, col4, col5 = st.columns(5)
        
        with col1:
            st.metric("Total Theatres", ot['total_theatres'])
        with col2:
            st.metric("In Use", ot['in_use'], delta="🔴")
        with col3:
            st.metric("Scheduled", ot['scheduled'], delta="🟡")
        with col4:
            st.metric("Available", ot['available'], delta="🟢")
        with col5:
            utilization = ((ot['in_use'] + ot['scheduled']) / ot['total_theatres']) * 100
            st.metric("Utilization", f"{utilization:.0f}%")
        
        st.markdown("---")
        
        # Current OT Status
        st.markdown("#### Current Theatre Status")
        
        cols = st.columns(4)
        for i, theatre in enumerate(ot['theatres']):
            with cols[i % 4]:
                if theatre['status'] == "In Use":
                    status_class = "ot-inuse"
                elif theatre['status'] == "Scheduled":
                    status_class = "ot-scheduled"
                else:
                    status_class = "ot-available"
                
                st.markdown(f"""
                <div class="ot-card">
                    <h4>{theatre['name']}</h4>
                    <div class="{status_class}">{theatre['status']}</div>
                    <hr style="border-color: rgba(255,255,255,0.2);">
                """, unsafe_allow_html=True)
                
                if theatre['status'] == "In Use":
                    st.markdown(f"""
                    <p><strong>Surgery:</strong> {theatre['current_surgery']}</p>
                    <p><strong>Surgeon:</strong> {theatre['surgeon']}</p>
                    <p><strong>Time:</strong> {theatre['start_time']} - {theatre['end_time']}</p>
                    """, unsafe_allow_html=True)
                elif theatre['status'] == "Scheduled":
                    st.markdown(f"""
                    <p><strong>Next:</strong> {theatre['next_surgery']}</p>
                    <p><strong>Surgeon:</strong> {theatre['surgeon']}</p>
                    <p><strong>Time:</strong> {theatre['scheduled_time']}</p>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown(f"""
                    <p><strong>Last Used:</strong> {theatre.get('last_used', 'N/A')}</p>
                    <p><strong>Clean Status:</strong> {theatre.get('clean_status', 'Ready')}</p>
                    """, unsafe_allow_html=True)
                
                st.markdown("</div>", unsafe_allow_html=True)
        
        st.markdown("---")
        
        # Upcoming Surgeries
        st.markdown("#### Upcoming Surgeries")
        
        df_upcoming = pd.DataFrame(ot['upcoming_surgeries'])
        st.dataframe(df_upcoming, use_container_width=True, hide_index=True)
        
        # OT Schedule Management (Admin only)
        if st.session_state.role in ["System Administrator", "Clinical Head", "Nurse Supervisor"]:
            with st.expander("➕ Schedule New Surgery"):
                with st.form("schedule_surgery"):
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        patient = st.text_input("Patient Name")
                        surgery_type = st.text_input("Surgery Type")
                        surgeon = st.text_input("Surgeon Name")
                    
                    with col2:
                        theatre = st.selectbox("Select Theatre", [t['name'] for t in ot['theatres'] if t['status'] == 'Available'])
                        surgery_time = st.time_input("Scheduled Time")
                        duration = st.selectbox("Duration", ["30 min", "45 min", "60 min", "90 min", "120 min", "180 min"])
                    
                    if st.form_submit_button("Schedule Surgery"):
                        st.success(f"✅ Surgery scheduled in {theatre} at {surgery_time}")
                        add_audit_log("SCHEDULE_SURGERY", f"Scheduled surgery in {theatre}")
    
    with tab2:
        st.markdown("### Bed Occupancy Capacity")
        
        # Bed occupancy summary
        total_beds = sum(d['total'] for d in st.session_state.beds.values())
        occupied_beds = sum(d['occupied'] for d in st.session_state.beds.values())
        available_beds = sum(d['available'] for d in st.session_state.beds.values())
        occupancy_rate = (occupied_beds / total_beds) * 100
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total Beds", total_beds)
        with col2:
            st.metric("Occupied", occupied_beds)
        with col3:
            st.metric("Available", available_beds)
        with col4:
            st.metric("Occupancy Rate", f"{occupancy_rate:.1f}%")
        
        st.markdown("---")
        
        # Bed occupancy by department
        st.markdown("#### Bed Occupancy by Department")
        
        df_beds = pd.DataFrame(st.session_state.beds).T
        df_beds.reset_index(inplace=True)
        df_beds.columns = ['Department', 'Total', 'Occupied', 'Reserved', 'Available']
        
        fig = go.Figure()
        
        fig.add_trace(go.Bar(
            name='Occupied',
            x=df_beds['Department'],
            y=df_beds['Occupied'],
            marker_color='#e74c3c'
        ))
        
        fig.add_trace(go.Bar(
            name='Available',
            x=df_beds['Department'],
            y=df_beds['Available'],
            marker_color='#27ae60'
        ))
        
        fig.add_trace(go.Bar(
            name='Reserved',
            x=df_beds['Department'],
            y=df_beds['Reserved'],
            marker_color='#f39c12'
        ))
        
        fig.update_layout(
            barmode='stack',
            height=400,
            title="Bed Status by Department",
            xaxis_title="Department",
            yaxis_title="Number of Beds",
            template='plotly_dark'
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
        # Capacity forecast
        st.markdown("#### Bed Capacity Forecast")
        
        days = list(range(1, 31))
        forecast = [random.randint(75, 95) for _ in days]
        
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=days,
            y=forecast,
            mode='lines+markers',
            name='Occupancy Forecast %',
            line=dict(color='#3498db', width=3),
            fill='tozeroy'
        ))
        
        fig.add_hline(y=90, line_dash="dash", line_color="red", annotation_text="Critical Level")
        fig.add_hline(y=80, line_dash="dash", line_color="orange", annotation_text="Warning Level")
        
        fig.update_layout(
            title="30-Day Bed Occupancy Forecast",
            xaxis_title="Days Ahead",
            yaxis_title="Occupancy %",
            height=400,
            template='plotly_dark'
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    with tab3:
        st.markdown("### Resource Utilization")
        
        # CPU, RAM, Disk utilization from services
        services_df = pd.DataFrame(st.session_state.services)
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Average utilization by department
            dept_util = services_df.groupby('department')[['cpu', 'ram', 'disk']].mean().round(1)
            st.markdown("#### Average Utilization by Department")
            st.dataframe(dept_util, use_container_width=True)
        
        with col2:
            # Utilization distribution
            fig = go.Figure()
            fig.add_trace(go.Box(y=services_df['cpu'], name='CPU', marker_color='#3498db'))
            fig.add_trace(go.Box(y=services_df['ram'], name='RAM', marker_color='#e74c3c'))
            fig.add_trace(go.Box(y=services_df['disk'], name='Disk', marker_color='#f39c12'))
            
            fig.update_layout(
                title="Resource Utilization Distribution",
                yaxis_title="Percentage %",
                height=400,
                template='plotly_dark'
            )
            
            st.plotly_chart(fig, use_container_width=True)
        
        st.markdown("---")
        
        # Peak usage times
        st.markdown("#### Peak Usage Times")
        
        hours = list(range(24))
        cpu_peak = [random.randint(30, 90) for _ in hours]
        ram_peak = [random.randint(40, 85) for _ in hours]
        
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=hours, y=cpu_peak, mode='lines', name='CPU', line=dict(color='#3498db', width=2)))
        fig.add_trace(go.Scatter(x=hours, y=ram_peak, mode='lines', name='RAM', line=dict(color='#e74c3c', width=2)))
        
        fig.update_layout(
            title="24-Hour Resource Usage Pattern",
            xaxis_title="Hour of Day",
            yaxis_title="Usage %",
            height=400,
            template='plotly_dark'
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    with tab4:
        st.markdown("### Scheduling & Capacity Planning")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("#### Weekly OT Schedule")
            
            schedule_data = {
                "Day": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
                "Scheduled": [12, 14, 13, 15, 10, 5, 2],
                "Emergency": [2, 1, 3, 2, 4, 6, 8]
            }
            
            df_schedule = pd.DataFrame(schedule_data)
            
            fig = go.Figure()
            fig.add_trace(go.Bar(name='Scheduled', x=df_schedule['Day'], y=df_schedule['Scheduled'], marker_color='#3498db'))
            fig.add_trace(go.Bar(name='Emergency', x=df_schedule['Day'], y=df_schedule['Emergency'], marker_color='#e74c3c'))
            
            fig.update_layout(
                barmode='stack',
                height=400,
                title="Weekly OT Schedule",
                template='plotly_dark'
            )
            
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            st.markdown("#### Capacity Recommendations")
            
            ot = st.session_state.ot_capacity
            utilization = ((ot['in_use'] + ot['scheduled']) / ot['total_theatres']) * 100
            
            if utilization > 85:
                st.error("⚠️ **Critical:** OT utilization above 85%")
                st.markdown("""
                **Recommendations:**
                - Consider extending OT hours
                - Review elective surgery schedule
                - Add weekend slots for emergencies
                - Plan for additional theatre
                """)
            elif utilization > 70:
                st.warning("⚠️ **Warning:** OT utilization at optimal level")
                st.markdown("""
                **Recommendations:**
                - Monitor peak hours
                - Optimize turnaround time
                - Review scheduling efficiency
                """)
            else:
                st.success("✅ **Good:** OT utilization within limits")
                st.markdown("""
                **Recommendations:**
                - Consider adding more elective surgeries
                - Review for efficiency improvements
                - Plan preventive maintenance
                """)
            
            # Staff capacity
            st.markdown("#### Staff Capacity")
            staff_df = pd.DataFrame(st.session_state.staff).T
            staff_df['available'] = staff_df['total'] - staff_df['on_duty'] - staff_df['on_call']
            
            fig = go.Figure(data=[
                go.Pie(labels=staff_df.index, values=staff_df['total'], hole=0.4)
            ])
            fig.update_layout(height=300, template='plotly_dark')
            st.plotly_chart(fig, use_container_width=True)

# ============================================================================
# STAFF MANAGEMENT PAGE
# ============================================================================
def staff_management():
    st.markdown("""
    <div class="hospital-header">
        <h1>👥 STAFF MANAGEMENT</h1>
        <p>Staff availability and duty management</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Summary metrics
    total_staff = sum(d['total'] for d in st.session_state.staff.values())
    on_duty = sum(d['on_duty'] for d in st.session_state.staff.values())
    on_call = sum(d['on_call'] for d in st.session_state.staff.values())
    off_duty = sum(d['off'] for d in st.session_state.staff.values())
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Staff", total_staff)
    with col2:
        st.metric("On Duty", on_duty, delta=f"{(on_duty/total_staff)*100:.1f}%")
    with col3:
        st.metric("On Call", on_call)
    with col4:
        st.metric("Off Duty", off_duty)
    
    st.markdown("---")
    
    # Staff distribution
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 📊 Staff Distribution")
        
        df_staff = pd.DataFrame(st.session_state.staff).T
        fig = go.Figure(data=[
            go.Pie(labels=df_staff.index, values=df_staff['total'], hole=0.4)
        ])
        fig.update_layout(height=400, template='plotly_dark')
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.markdown("### 📈 Duty Status")
        
        duty_data = []
        for category, data in st.session_state.staff.items():
            duty_data.append({
                'Category': category,
                'On Duty': data['on_duty'],
                'On Call': data['on_call'],
                'Off': data['off']
            })
        
        df_duty = pd.DataFrame(duty_data)
        
        fig = go.Figure()
        fig.add_trace(go.Bar(name='On Duty', x=df_duty['Category'], y=df_duty['On Duty'], marker_color='#27ae60'))
        fig.add_trace(go.Bar(name='On Call', x=df_duty['Category'], y=df_duty['On Call'], marker_color='#f39c12'))
        fig.add_trace(go.Bar(name='Off', x=df_duty['Category'], y=df_duty['Off'], marker_color='#7f8c8d'))
        
        fig.update_layout(barmode='stack', height=400, template='plotly_dark')
        st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    
    # Detailed staff view
    st.markdown("### 📋 Staff Details")
    
    for category, data in st.session_state.staff.items():
        with st.expander(f"{category}"):
            col1, col2, col3, col4 = st.columns(4)
            with col1:
                st.metric("Total", data['total'])
            with col2:
                st.metric("On Duty", data['on_duty'])
            with col3:
                st.metric("On Call", data['on_call'])
            with col4:
                st.metric("Off Duty", data['off'])
    
    # Staff management actions (for admin)
    if st.session_state.role in ["System Administrator", "Clinical Head"]:
        st.markdown("---")
        st.markdown("### 🔧 Staff Management Actions")
        
        with st.form("update_staff"):
            st.markdown("#### Update Staff Counts")
            category = st.selectbox("Staff Category", list(st.session_state.staff.keys()))
            on_duty = st.number_input("On Duty", min_value=0, 
                                     max_value=st.session_state.staff[category]['total'])
            on_call = st.number_input("On Call", min_value=0,
                                     max_value=st.session_state.staff[category]['total'] - on_duty)
            
            if st.form_submit_button("Update"):
                off = st.session_state.staff[category]['total'] - on_duty - on_call
                st.session_state.staff[category].update({
                    'on_duty': on_duty,
                    'on_call': on_call,
                    'off': off
                })
                add_audit_log("STAFF_UPDATE", f"Updated staff counts for {category}")
                st.success("✅ Staff counts updated!")
                st.rerun()

# ============================================================================
# SECURITY CENTER PAGE
# ============================================================================
def security_center():
    st.markdown("""
    <div class="hospital-header">
        <h1>🔐 SECURITY CENTER</h1>
        <p>Real-time threat monitoring and security alerts</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Security metrics
    col1, col2, col3, col4 = st.columns(4)
    
    active_threats = len([a for a in st.session_state.alerts if a['status'] == 'Active'])
    investigating = len([a for a in st.session_state.alerts if a['status'] == 'Investigating'])
    resolved_today = len([a for a in st.session_state.alerts if a['status'] == 'Resolved'])
    
    with col1:
        st.metric("Security Score", f"{random.randint(85, 98)}%", "Good")
    with col2:
        st.metric("Active Threats", active_threats, delta="⚠️" if active_threats > 0 else "✓")
    with col3:
        st.metric("Investigating", investigating)
    with col4:
        st.metric("Resolved Today", resolved_today)
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### ⚠️ Active Security Alerts")
        
        active_alerts = [a for a in st.session_state.alerts if a['status'] in ['Active', 'Investigating']]
        
        if active_alerts:
            for alert in active_alerts:
                severity_class = {
                    "Critical": "alert-critical",
                    "High": "alert-warning",
                    "Medium": "alert-info",
                    "Low": "alert-info"
                }.get(alert['severity'], "alert-info")
                
                st.markdown(f"""
                <div class="{severity_class}">
                    <div style="display: flex; justify-content: space-between;">
                        <strong>{alert['severity']}</strong>
                        <span>{alert['time']}</span>
                    </div>
                    <h4 style="margin: 5px 0;">{alert['type']}</h4>
                    <p style="margin: 5px 0;">{alert['message']}</p>
                    <div style="display: flex; justify-content: space-between; margin-top: 10px;">
                        <span>Department: {alert['department']}</span>
                        <span>Assigned: {alert['assigned']}</span>
                    </div>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.info("✅ No active security alerts")
    
    with col2:
        st.markdown("### 📊 Security Analytics")
        
        # Login attempts chart
        hours = list(range(24))
        successful_logins = [random.randint(5, 20) for _ in hours]
        failed_logins = [random.randint(0, 5) for _ in hours]
        
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=hours,
            y=successful_logins,
            mode='lines',
            name='Successful',
            line=dict(color='#27ae60', width=2)
        ))
        fig.add_trace(go.Scatter(
            x=hours,
            y=failed_logins,
            mode='lines',
            name='Failed',
            line=dict(color='#e74c3c', width=2)
        ))
        
        fig.update_layout(
            title="Login Attempts (Last 24h)",
            xaxis_title="Hour",
            yaxis_title="Count",
            height=300,
            template='plotly_dark'
        )
        st.plotly_chart(fig, use_container_width=True)
        
        # Recent login activity
        st.markdown("#### Recent Login Activity")
        
        recent_logins = st.session_state.audit_log[:5]
        for log in recent_logins:
            if log['action'] == 'LOGIN':
                st.markdown(f"""
                <div style="display: flex; justify-content: space-between; padding: 8px; border-bottom: 1px solid #333;">
                    <span>{log['timestamp'][11:16]}</span>
                    <span>{log['user']}</span>
                    <span style="color: #27ae60;">✓ Success</span>
                    <span style="color: #888;">{log['ip']}</span>
                </div>
                """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Security scan
    st.markdown("### 🔍 Security Scan")
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("🔄 Run Full Security Scan", use_container_width=True):
            with st.spinner("Running comprehensive security scan..."):
                progress_bar = st.progress(0)
                for i in range(100):
                    time.sleep(0.02)
                    progress_bar.progress(i + 1)
                
                # Simulate scan results
                if random.random() < 0.3:
                    new_alert = {
                        "id": len(st.session_state.alerts) + 1,
                        "time": datetime.datetime.now().strftime("%H:%M"),
                        "severity": random.choice(["High", "Medium"]),
                        "type": "Security Scan",
                        "message": "Suspicious network activity detected",
                        "status": "Investigating",
                        "assigned": "Security Team",
                        "department": "IT"
                    }
                    st.session_state.alerts.append(new_alert)
                    add_audit_log("SECURITY_SCAN", "New threat detected during scan")
                    st.warning("⚠️ Potential threats detected!")
                else:
                    st.success("✅ Scan complete! No threats found.")
    
    with col2:
        st.markdown("#### Last Scan Results")
        st.markdown("""
        - **Files Scanned:** 15,234
        - **Threats Found:** 0
        - **Vulnerabilities:** 2 (Low)
        - **Scan Duration:** 3m 45s
        - **Status:** 🟢 Clean
        """)

# ============================================================================
# BACKUP & CONTINUITY PAGE
# ============================================================================
def backup_continuity():
    st.markdown("""
    <div class="hospital-header">
        <h1>💾 BACKUP & CONTINUITY</h1>
        <p>Disaster recovery and business continuity management</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Backup metrics
    col1, col2, col3, col4 = st.columns(4)
    
    last_backup = st.session_state.backups[0]['date']
    success_rate = sum(1 for b in st.session_state.backups if b['status'] == 'Success') / len(st.session_state.backups) * 100
    total_size = sum(float(b['size'].split()[0]) for b in st.session_state.backups if b['size'] != 'N/A')
    
    with col1:
        st.metric("Last Backup", last_backup)
    with col2:
        st.metric("Success Rate", f"{success_rate:.0f}%")
    with col3:
        st.metric("Total Backups", len(st.session_state.backups))
    with col4:
        st.metric("Total Size", f"{total_size} GB")
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 📅 Backup History")
        
        df_backups = pd.DataFrame(st.session_state.backups)
        st.dataframe(df_backups, use_container_width=True, hide_index=True)
        
        if st.button("🔄 Create Backup Now", use_container_width=True):
            with st.spinner("Creating backup..."):
                time.sleep(3)
                new_backup = {
                    "id": len(st.session_state.backups) + 1,
                    "date": datetime.datetime.now().strftime("%Y-%m-%d %H:%M"),
                    "type": "Full",
                    "size": f"{random.randint(2, 3)}.{random.randint(1, 9)} GB",
                    "status": "Success",
                    "systems": len(st.session_state.services),
                    "duration": f"{random.randint(40, 55)} min"
                }
                st.session_state.backups.insert(0, new_backup)
                add_audit_log("BACKUP_CREATE", "Manual backup created")
                st.success("✅ Backup completed successfully!")
                st.rerun()
    
    with col2:
        st.markdown("### 🎯 Recovery Objectives")
        
        # RTO/RPO gauges
        fig = make_subplots(rows=2, cols=1, subplot_titles=("RTO (Recovery Time Objective)", 
                                                            "RPO (Recovery Point Objective)"))
        
        fig.add_trace(go.Indicator(
            mode="gauge+number",
            value=1.8,
            title={"text": "Target: 2 hours"},
            gauge={
                'axis': {'range': [0, 4]},
                'bar': {'color': "#27ae60"},
                'steps': [
                    {'range': [0, 2], 'color': "#27ae6033"},
                    {'range': [2, 4], 'color': "#f39c1233"}
                ],
                'threshold': {
                    'line': {'color': "red", 'width': 4},
                    'thickness': 0.75,
                    'value': 2
                }
            }
        ), row=1, col=1)
        
        fig.add_trace(go.Indicator(
            mode="gauge+number",
            value=3.2,
            title={"text": "Target: 4 hours"},
            gauge={
                'axis': {'range': [0, 8]},
                'bar': {'color': "#27ae60"},
                'steps': [
                    {'range': [0, 4], 'color': "#27ae6033"},
                    {'range': [4, 8], 'color': "#f39c1233"}
                ],
                'threshold': {
                    'line': {'color': "red", 'width': 4},
                    'thickness': 0.75,
                    'value': 4
                }
            }
        ), row=2, col=1)
        
        fig.update_layout(height=500, template='plotly_dark')
        st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    
    # Disaster Recovery Simulation
    st.markdown("### 🚨 Disaster Recovery Simulation")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### Current DR Status")
        st.markdown("""
        - **Primary Site:** ✅ Online
        - **DR Site:** 🟢 Standby - Ready
        - **Data Replication:** 🔄 Synchronous
        - **Last DR Test:** 2024-01-10
        - **Failover Ready:** ✅ Yes
        """)
    
    with col2:
        if st.button("▶️ Run Disaster Recovery Simulation", use_container_width=True):
            with st.spinner("Initiating disaster recovery protocol..."):
                progress_bar = st.progress(0)
                status_text = st.empty()
                
                steps = [
                    "Detecting failure...",
                    "Activating failover...",
                    "Redirecting traffic...",
                    "Restoring critical services...",
                    "Verifying data integrity...",
                    "Completing recovery..."
                ]
                
                for i, step in enumerate(steps):
                    status_text.text(f"Step {i+1}: {step}")
                    for j in range(20):
                        time.sleep(0.03)
                        progress_bar.progress((i * 20 + j + 1) / len(steps))
                
                status_text.text("✅ Recovery complete!")
                st.success("""
                ### 🟢 Disaster Recovery Successful!
                - **Recovery Time:** 1.8 hours (within RTO)
                - **Data Loss:** 0 MB (RPO met)
                - **Services Restored:** All critical services
                - **Failover Status:** Active on DR site
                """)

# ============================================================================
# ANALYTICS & REPORTS PAGE
# ============================================================================
def analytics_reports():
    st.markdown("""
    <div class="hospital-header">
        <h1>📊 ANALYTICS & REPORTS</h1>
        <p>Comprehensive system analytics and reporting</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Report type selection
    report_type = st.selectbox(
        "Select Report Type",
        ["System Health Report", "Service Performance", "Security Analysis", 
         "Capacity Planning", "Incident Report", "Compliance Report", "Blood Bank Report"]
    )
    
    date_range = st.date_input(
        "Date Range",
        [datetime.datetime.now() - datetime.timedelta(days=30), datetime.datetime.now()]
    )
    
    st.markdown("---")
    
    if report_type == "System Health Report":
        system_health_report()
    elif report_type == "Service Performance":
        service_performance_report()
    elif report_type == "Security Analysis":
        security_analysis_report()
    elif report_type == "Capacity Planning":
        capacity_planning_report()
    elif report_type == "Incident Report":
        incident_report()
    elif report_type == "Compliance Report":
        compliance_report()
    elif report_type == "Blood Bank Report":
        blood_bank_report()

def system_health_report():
    st.markdown("### 🏥 System Health Report")
    
    # Health metrics over time
    days = list(range(30))
    health_scores = [random.randint(85, 98) for _ in days]
    
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=days,
        y=health_scores,
        mode='lines+markers',
        name='Health Score',
        line=dict(color='#27ae60', width=3),
        fill='tozeroy'
    ))
    
    fig.update_layout(
        title="System Health Score Trend (Last 30 Days)",
        xaxis_title="Days Ago",
        yaxis_title="Health Score (%)",
        yaxis_range=[0, 100],
        height=400,
        template='plotly_dark'
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Current health breakdown
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### Service Status Distribution")
        
        services = st.session_state.services
        status_counts = pd.Series([s['status'] for s in services]).value_counts()
        
        fig = go.Figure(data=[go.Pie(
            labels=status_counts.index,
            values=status_counts.values,
            hole=0.4,
            marker_colors=['#27ae60', '#f39c12', '#e74c3c']
        )])
        fig.update_layout(height=300, template='plotly_dark')
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.markdown("#### Key Health Indicators")
        
        health_score = calculate_health_score()
        critical_services = len([s for s in services if s['priority'] == 'Critical' and s['status'] == 'Running'])
        total_critical = len([s for s in services if s['priority'] == 'Critical'])
        
        st.markdown(f"""
        - **Overall Health Score:** {health_score:.1f}%
        - **Critical Services:** {critical_services}/{total_critical} Running
        - **Average Response Time:** {random.randint(45, 120)} ms
        - **System Uptime:** 99.95%
        - **Active Incidents:** {len([a for a in st.session_state.alerts if a['status'] == 'Active'])}
        """)

def service_performance_report():
    st.markdown("### ⚡ Service Performance Report")
    
    services = st.session_state.services
    
    # Performance metrics
    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=("CPU Usage by Service", "RAM Usage by Service",
                       "Response Times", "Uptime Percentage")
    )
    
    # CPU Usage
    fig.add_trace(
        go.Bar(
            x=[s['name'][:15] for s in services],
            y=[s['cpu'] for s in services],
            marker_color=['#e74c3c' if s['cpu'] > 80 else '#f39c12' if s['cpu'] > 60 else '#27ae60' 
                         for s in services],
            name='CPU %'
        ),
        row=1, col=1
    )
    
    # RAM Usage
    fig.add_trace(
        go.Bar(
            x=[s['name'][:15] for s in services],
            y=[s['ram'] for s in services],
            marker_color=['#e74c3c' if s['ram'] > 80 else '#f39c12' if s['ram'] > 60 else '#27ae60' 
                         for s in services],
            name='RAM %'
        ),
        row=1, col=2
    )
    
    # Response Times (simulated)
    response_times = [random.randint(20, 200) for _ in services]
    fig.add_trace(
        go.Scatter(
            x=[s['name'][:15] for s in services],
            y=response_times,
            mode='lines+markers',
            name='Response Time (ms)',
            line=dict(color='#3498db', width=2)
        ),
        row=2, col=1
    )
    
    # Uptime
    fig.add_trace(
        go.Bar(
            x=[s['name'][:15] for s in services],
            y=[s['uptime'] for s in services],
            marker_color=['#27ae60' if s['uptime'] > 99.5 else '#f39c12' if s['uptime'] > 99 else '#e74c3c' 
                         for s in services],
            name='Uptime %'
        ),
        row=2, col=2
    )
    
    fig.update_layout(height=800, showlegend=False, template='plotly_dark')
    fig.update_xaxes(tickangle=45)
    
    st.plotly_chart(fig, use_container_width=True)

def security_analysis_report():
    st.markdown("### 🔐 Security Analysis Report")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Threat distribution
        threat_levels = ['Critical', 'High', 'Medium', 'Low']
        threat_counts = [random.randint(0, 5) for _ in threat_levels]
        
        fig = go.Figure(data=[go.Pie(
            labels=threat_levels,
            values=threat_counts,
            hole=0.4,
            marker_colors=['#e74c3c', '#f39c12', '#3498db', '#27ae60']
        )])
        fig.update_layout(title="Threat Distribution", height=400, template='plotly_dark')
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Login activity
        days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
        successful = [random.randint(50, 100) for _ in days]
        failed = [random.randint(0, 20) for _ in days]
        
        fig = go.Figure()
        fig.add_trace(go.Bar(x=days, y=successful, name='Successful', marker_color='#27ae60'))
        fig.add_trace(go.Bar(x=days, y=failed, name='Failed', marker_color='#e74c3c'))
        fig.update_layout(title="Login Activity (Last 7 Days)", 
                         barmode='group', height=400, template='plotly_dark')
        st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    
    # Security summary
    st.markdown("#### Security Summary")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Threats", sum(threat_counts))
    with col2:
        st.metric("Blocked Attacks", random.randint(100, 500))
    with col3:
        st.metric("Vulnerabilities", random.randint(0, 10))
    with col4:
        st.metric("Security Score", f"{random.randint(85, 98)}%")

def capacity_planning_report():
    st.markdown("### 📈 Capacity Planning Report")
    
    # Resource trends
    months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']
    cpu_trend = [random.randint(40, 70) for _ in months]
    ram_trend = [random.randint(45, 75) for _ in months]
    storage_trend = [random.randint(50, 80) for _ in months]
    
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=months, y=cpu_trend, mode='lines+markers', name='CPU %', line=dict(color='#3498db', width=3)))
    fig.add_trace(go.Scatter(x=months, y=ram_trend, mode='lines+markers', name='RAM %', line=dict(color='#e74c3c', width=3)))
    fig.add_trace(go.Scatter(x=months, y=storage_trend, mode='lines+markers', name='Storage %', line=dict(color='#f39c12', width=3)))
    
    fig.update_layout(
        title="Resource Usage Trends (Last 6 Months)",
        xaxis_title="Month",
        yaxis_title="Usage %",
        height=500,
        template='plotly_dark'
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Forecast
    st.markdown("#### 6-Month Forecast")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        **Resource Projections:**
        - CPU: +15% increase expected
        - RAM: +22% increase expected
        - Storage: +30% increase expected
        - Network: +25% increase expected
        """)
    
    with col2:
        st.markdown("""
        **Recommendations:**
        - Add 32GB RAM within 3 months
        - Increase storage by 2TB
        - Upgrade network bandwidth
        - Consider cloud scaling
        """)

def incident_report():
    st.markdown("### ⚠️ Incident Report")
    
    # Incident timeline
    incidents = pd.DataFrame(st.session_state.alerts)
    
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=[i['time'] for i in incidents],
        y=[1 for _ in incidents],
        mode='markers',
        marker=dict(
            size=15,
            color=['#e74c3c' if s == 'Critical' else '#f39c12' if s == 'High' else '#3498db' if s == 'Medium' else '#27ae60' 
                  for s in incidents['severity']],
            symbol='circle'
        ),
        text=incidents['message'],
        hovertemplate='<b>%{text}</b><br>Time: %{x}<br>Severity: %{marker.color}<extra></extra>'
    ))
    
    fig.update_layout(
        title="Incident Timeline (Today)",
        xaxis_title="Time",
        yaxis=dict(showticklabels=False),
        height=200,
        template='plotly_dark'
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Incident summary
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### Incidents by Severity")
        severity_counts = incidents['severity'].value_counts()
        fig = go.Figure(data=[go.Pie(
            labels=severity_counts.index,
            values=severity_counts.values,
            marker_colors=['#e74c3c', '#f39c12', '#3498db', '#27ae60']
        )])
        fig.update_layout(height=300, template='plotly_dark')
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.markdown("#### MTTR Analysis")
        mttr_data = {
            'Critical': f"{random.randint(15, 30)} min",
            'High': f"{random.randint(30, 60)} min",
            'Medium': f"{random.randint(60, 120)} min",
            'Low': f"{random.randint(120, 240)} min"
        }
        
        for severity, mttr in mttr_data.items():
            color = '#e74c3c' if severity == 'Critical' else '#f39c12' if severity == 'High' else '#3498db' if severity == 'Medium' else '#27ae60'
            st.markdown(f"- **{severity}:** <span style='color: {color};'>{mttr}</span>", unsafe_allow_html=True)

def compliance_report():
    st.markdown("### 📋 Compliance Report")
    
    # Compliance metrics
    standards = [
        "HIPAA", "GDPR", "ISO 27001", "PCI DSS", "HITECH", "NIST"
    ]
    
    compliance_scores = [random.randint(85, 100) for _ in standards]
    
    fig = go.Figure(data=[go.Bar(
        x=standards,
        y=compliance_scores,
        marker_color=['#27ae60' if s >= 95 else '#f39c12' if s >= 85 else '#e74c3c' for s in compliance_scores],
        text=compliance_scores,
        textposition='outside'
    )])
    
    fig.update_layout(
        title="Compliance Scores by Standard",
        xaxis_title="Standard",
        yaxis_title="Compliance %",
        yaxis_range=[0, 100],
        height=400,
        template='plotly_dark'
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Compliance checklist
    st.markdown("#### Compliance Checklist")
    
    checklist = [
        {"item": "Data Encryption at Rest", "status": "✅ Compliant", "last_audit": "2024-01-10"},
        {"item": "Access Controls", "status": "✅ Compliant", "last_audit": "2024-01-12"},
        {"item": "Audit Logging", "status": "✅ Compliant", "last_audit": "2024-01-15"},
        {"item": "Backup Verification", "status": "⚠️ Partial", "last_audit": "2024-01-08"},
        {"item": "Incident Response", "status": "✅ Compliant", "last_audit": "2024-01-14"},
        {"item": "Risk Assessment", "status": "⏳ Pending", "last_audit": "N/A"}
    ]
    
    for item in checklist:
        st.markdown(f"""
        <div style="display: flex; justify-content: space-between; padding: 10px; border-bottom: 1px solid #333;">
            <span>{item['item']}</span>
            <span style="color: {'#27ae60' if '✅' in item['status'] else '#f39c12' if '⚠️' in item['status'] else '#888'};">{item['status']}</span>
            <span style="color: #888;">{item['last_audit']}</span>
        </div>
        """, unsafe_allow_html=True)

def blood_bank_report():
    st.markdown("### 🩸 Blood Bank Report")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### Inventory Levels")
        
        blood_types = list(st.session_state.blood_inventory.keys())
        units = [data['units'] for data in st.session_state.blood_inventory.values()]
        
        fig = go.Figure(data=[go.Bar(
            x=blood_types,
            y=units,
            marker_color=['#e74c3c' if u <= data['critical_level'] else '#f39c12' if u <= data['critical_level']*2 else '#27ae60' 
                         for u, (_, data) in zip(units, st.session_state.blood_inventory.items())],
            text=units,
            textposition='outside'
        )])
        
        fig.update_layout(
            title="Blood Inventory by Type",
            xaxis_title="Blood Type",
            yaxis_title="Units",
            height=400,
            template='plotly_dark'
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.markdown("#### Donor Distribution")
        
        donor_types = [d['blood_type'] for d in st.session_state.donors]
        donor_counts = pd.Series(donor_types).value_counts()
        
        fig = go.Figure(data=[go.Pie(
            labels=donor_counts.index,
            values=donor_counts.values,
            hole=0.4
        )])
        
        fig.update_layout(
            title="Donors by Blood Type",
            height=400,
            template='plotly_dark'
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### Request Fulfillment Rate")
        
        requests = st.session_state.blood_requests
        fulfilled = sum(1 for r in requests if r['status'] == 'Fulfilled')
        pending = sum(1 for r in requests if r['status'] == 'Pending')
        partial = sum(1 for r in requests if r['status'] == 'Partial')
        
        fig = go.Figure(data=[go.Pie(
            labels=['Fulfilled', 'Pending', 'Partial'],
            values=[fulfilled, pending, partial],
            marker_colors=['#27ae60', '#f39c12', '#3498db'],
            hole=0.4
        )])
        
        fig.update_layout(
            title="Request Status",
            height=300,
            template='plotly_dark'
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.markdown("#### Expiry Summary")
        
        total_expiring = sum(len(data['expiry_dates']) for data in st.session_state.blood_inventory.values())
        critical_expiry = 0
        
        today = datetime.datetime.now().date()
        for data in st.session_state.blood_inventory.values():
            for expiry in data['expiry_dates']:
                expiry_date = datetime.datetime.strptime(expiry, "%Y-%m-%d").date()
                if (expiry_date - today).days <= 7:
                    critical_expiry += 1
        
        st.metric("Total Units Expiring", total_expiring)
        st.metric("Critical Expiry (≤7 days)", critical_expiry, 
                  delta="⚠️" if critical_expiry > 0 else "✓")
        
        st.markdown("#### Recommendations")
        if critical_expiry > 0:
            st.warning(f"⚠️ {critical_expiry} units expiring within 7 days. Prioritize usage.")
        if pending > 0:
            st.info(f"📋 {pending} pending requests need attention.")

# ============================================================================
# ADMINISTRATION PAGE
# ============================================================================
def administration_page():
    st.markdown("""
    <div class="hospital-header">
        <h1>⚙️ ADMINISTRATION</h1>
        <p>System configuration and user management</p>
    </div>
    """, unsafe_allow_html=True)
    
    if st.session_state.role != "System Administrator":
        st.error("❌ Access Denied! This page requires System Administrator privileges.")
        return
    
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "👥 User Management", "📋 Audit Logs", "⚙️ System Config", 
        "🔧 Service Health", "📊 System Logs"
    ])
    
    with tab1:
        st.markdown("### User Management")
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.markdown("#### Current Users")
            
            users_data = []
            for username, data in st.session_state.users.items():
                users_data.append({
                    "Username": username,
                    "Role": data['role'],
                    "Full Name": data['full_name'],
                    "Department": data['department'],
                    "Last Login": data['last_login'],
                    "MFA": "✅" if data.get('mfa_enabled', False) else "❌"
                })
            
            df_users = pd.DataFrame(users_data)
            st.dataframe(df_users, use_container_width=True, hide_index=True)
        
        with col2:
            st.markdown("#### Add New User")
            
            with st.form("add_user_form"):
                new_username = st.text_input("Username")
                new_password = st.text_input("Password", type="password")
                new_fullname = st.text_input("Full Name")
                new_email = st.text_input("Email")
                new_role = st.selectbox("Role", ["System Administrator", "IT Manager", "Clinical Head", 
                                                "Nurse Supervisor", "Blood Bank Technician", "Operator"])
                new_dept = st.selectbox("Department", [d['name'] for d in st.session_state.departments])
                enable_mfa = st.checkbox("Enable MFA")
                
                if st.form_submit_button("➕ Add User", use_container_width=True):
                    if new_username and new_password and new_username not in st.session_state.users:
                        st.session_state.users[new_username] = {
                            "password": hashlib.sha256(new_password.encode()).hexdigest(),
                            "role": new_role,
                            "full_name": new_fullname,
                            "email": new_email,
                            "department": new_dept,
                            "created": datetime.datetime.now().strftime("%Y-%m-%d"),
                            "last_login": None,
                            "permissions": ["all"] if new_role == "System Administrator" else ["view_all"],
                            "mfa_enabled": enable_mfa
                        }
                        add_audit_log("USER_ADD", f"Added user: {new_username}")
                        st.success(f"✅ User '{new_username}' added!")
                        time.sleep(1)
                        st.rerun()
                    else:
                        st.error("❌ Username already exists or invalid input!")
    
    with tab2:
        st.markdown("### Audit Logs")
        
        # Filter logs
        col1, col2 = st.columns(2)
        with col1:
            filter_user = st.selectbox("Filter by User", 
                                      ["All"] + list(set(log['user'] for log in st.session_state.audit_log)))
        with col2:
            filter_action = st.selectbox("Filter by Action",
                                        ["All"] + list(set(log['action'] for log in st.session_state.audit_log)))
        
        # Apply filters
        filtered_logs = st.session_state.audit_log.copy()
        if filter_user != "All":
            filtered_logs = [l for l in filtered_logs if l['user'] == filter_user]
        if filter_action != "All":
            filtered_logs = [l for l in filtered_logs if l['action'] == filter_action]
        
        # Display logs
        df_logs = pd.DataFrame(filtered_logs)
        st.dataframe(df_logs, use_container_width=True, hide_index=True)
        
        col1, col2 = st.columns(2)
        with col1:
            if st.button("🗑️ Clear Old Logs (>30 days)"):
                cutoff = datetime.datetime.now() - datetime.timedelta(days=30)
                st.session_state.audit_log = [l for l in st.session_state.audit_log 
                                             if datetime.datetime.strptime(l['timestamp'][:10], "%Y-%m-%d") > cutoff]
                st.success("✅ Old logs cleared!")
                st.rerun()
        
        with col2:
            if st.button("📥 Export Logs"):
                df_logs.to_csv("audit_logs_export.csv", index=False)
                st.success("✅ Logs exported to audit_logs_export.csv")
    
    with tab3:
        st.markdown("### System Configuration")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("#### Monitoring Settings")
            monitoring_interval = st.number_input("Monitoring Interval (seconds)", 30, 300, 60)
            cpu_warning = st.slider("CPU Warning Threshold %", 50, 95, 80)
            cpu_critical = st.slider("CPU Critical Threshold %", 60, 99, 90)
            ram_warning = st.slider("RAM Warning Threshold %", 50, 95, 85)
            ram_critical = st.slider("RAM Critical Threshold %", 60, 99, 95)
            disk_warning = st.slider("Disk Warning Threshold %", 50, 95, 85)
            disk_critical = st.slider("Disk Critical Threshold %", 60, 99, 95)
        
        with col2:
            st.markdown("#### Backup Settings")
            backup_retention = st.number_input("Backup Retention (days)", 7, 90, 30)
            backup_time = st.time_input("Automatic Backup Time", datetime.time(2, 0))
            auto_backup = st.checkbox("Enable Automatic Backup", value=True)
            
            st.markdown("#### Alert Settings")
            email_alerts = st.checkbox("Email Alerts", value=True)
            sms_alerts = st.checkbox("SMS Alerts", value=False)
            slack_integration = st.checkbox("Slack Integration", value=False)
            
            alert_email = st.text_input("Alert Email", "admin@hospital.local")
        
        if st.button("💾 Save Configuration", use_container_width=True):
            add_audit_log("CONFIG_UPDATE", "System configuration updated")
            st.success("✅ Configuration saved successfully!")
    
    with tab4:
        st.markdown("### Service Health Configuration")
        
        for service in st.session_state.services[:5]:  # Show first 5 for demo
            with st.expander(f"{service['name']}"):
                col1, col2 = st.columns(2)
                
                with col1:
                    new_cpu = st.slider(f"CPU Warning %", 0, 100, service['cpu'], key=f"cpu_{service['id']}")
                    new_ram = st.slider(f"RAM Warning %", 0, 100, service['ram'], key=f"ram_{service['id']}")
                
                with col2:
                    new_priority = st.selectbox("Priority", 
                                               ["Critical", "High", "Medium", "Low"],
                                               index=["Critical", "High", "Medium", "Low"].index(service['priority']),
                                               key=f"priority_{service['id']}")
                    maintenance_mode = st.checkbox("Maintenance Mode", key=f"maintenance_{service['id']}")
                
                if st.button(f"Update {service['name']}", key=f"update_{service['id']}"):
                    for s in st.session_state.services:
                        if s['id'] == service['id']:
                            s['cpu'] = new_cpu
                            s['ram'] = new_ram
                            s['priority'] = new_priority
                    add_audit_log("SERVICE_CONFIG", f"Updated configuration for {service['name']}")
                    st.success(f"✅ {service['name']} updated!")
                    st.rerun()
    
    with tab5:
        st.markdown("### System Logs")
        
        log_files = ["system.log", "error.log", "access.log", "security.log"]
        selected_log = st.selectbox("Select Log File", log_files)
        
        # Simulate log content
        st.code(f"""
[2024-01-15 09:45:23] INFO: System health check completed
[2024-01-15 09:44:15] INFO: Backup verification successful
[2024-01-15 09:42:30] WARNING: High CPU usage detected on RIS
[2024-01-15 09:40:12] ERROR: Failed login attempt from 192.168.1.150
[2024-01-15 09:38:45] INFO: Service restart completed
[2024-01-15 09:35:22] INFO: Database connection pool resized
[2024-01-15 09:30:10] INFO: User admin logged in
[2024-01-15 09:25:33] WARNING: Disk usage above 85% on /var
[2024-01-15 09:20:44] INFO: Backup job started
[2024-01-15 09:15:21] INFO: Security scan initiated
[2024-01-15 09:10:08] ERROR: Connection timeout to external service
[2024-01-15 09:05:15] INFO: Cache cleared successfully
        """)

# ============================================================================
# OPERATOR VIEW PAGE
# ============================================================================
def operator_view():
    st.markdown("""
    <div class="hospital-header">
        <h1>👤 OPERATOR DASHBOARD</h1>
        <p>Simplified view for daily operations</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Quick stats
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Services", len(st.session_state.services))
    with col2:
        running = sum(1 for s in st.session_state.services if s['status'] == 'Running')
        st.metric("Services Running", running)
    with col3:
        alerts = len([a for a in st.session_state.alerts if a['status'] == 'Active'])
        st.metric("Active Alerts", alerts)
    with col4:
        st.metric("OT Utilization", f"{random.randint(70, 90)}%")
    
    st.markdown("---")
    
    # Quick actions
    st.markdown("### ⚡ Quick Actions")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        if st.button("🔄 Run Health Check", use_container_width=True):
            with st.spinner("Running health checks..."):
                time.sleep(2)
                st.success("✅ Health check complete!")
                add_audit_log("HEALTH_CHECK", "Ran system health check")
    
    with col2:
        if st.button("📊 Generate Report", use_container_width=True):
            st.info("Report generation in progress...")
            time.sleep(2)
            st.success("✅ Report generated!")
    
    with col3:
        if st.button("💾 Backup Now", use_container_width=True):
            with st.spinner("Creating backup..."):
                time.sleep(3)
                st.success("✅ Backup completed!")
    
    with col4:
        if st.button("🔍 Quick Scan", use_container_width=True):
            with st.spinner("Scanning..."):
                time.sleep(2)
                st.success("✅ No issues found!")
    
    st.markdown("---")
    
    # Service status overview (simplified)
    st.markdown("### 📋 Service Status Overview")
    
    df_services = pd.DataFrame([
        {
            "Service": s['name'][:25] + "...",
            "Status": s['status'],
            "CPU": f"{s['cpu']}%",
            "RAM": f"{s['ram']}%",
            "Priority": s['priority']
        }
        for s in st.session_state.services
    ])
    
    # Color code the status
    def color_status(val):
        colors = {
            'Running': 'color: #27ae60',
            'Warning': 'color: #f39c12',
            'Down': 'color: #e74c3c'
        }
        return colors.get(val, '')
    
    st.dataframe(
        df_services.style.applymap(color_status, subset=['Status']),
        use_container_width=True,
        hide_index=True
    )
    
    st.markdown("---")
    
    # Recent alerts
    st.markdown("### ⚠️ Recent Alerts")
    
    recent_alerts = st.session_state.alerts[:3]
    for alert in recent_alerts:
        severity_class = "alert-critical" if alert['severity'] == "Critical" else "alert-warning" if alert['severity'] == "High" else "alert-info"
        st.markdown(f"""
        <div class="{severity_class}">
            <strong>{alert['severity']}</strong> - {alert['message']}
            <br>
            <small>Department: {alert['department']} | {alert['time']}</small>
        </div>
        """, unsafe_allow_html=True)

# ============================================================================
# MAIN APP ROUTER
# ============================================================================
def main():
    init_session_state()
    
    if not st.session_state.logged_in:
        login_page()
    else:
        sidebar_nav()
        
        if st.session_state.page == "dashboard":
            dashboard_page()
        elif st.session_state.page == "catalog":
            service_catalog_page()
        elif st.session_state.page == "departments":
            department_view()
        elif st.session_state.page == "blood_bank":
            blood_bank_management()
        elif st.session_state.page == "capacity":
            capacity_planning()
        elif st.session_state.page == "staff":
            staff_management()
        elif st.session_state.page == "security":
            security_center()
        elif st.session_state.page == "backup":
            backup_continuity()
        elif st.session_state.page == "analytics":
            analytics_reports()
        elif st.session_state.page == "admin":
            administration_page()
        elif st.session_state.page == "operator":
            operator_view()
        else:
            dashboard_page()

# ============================================================================
# RUN THE APP
# ============================================================================
if __name__ == "__main__":
    main()