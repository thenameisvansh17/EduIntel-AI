"""Configuration for EduIntel AI Dataset Generator"""
"""
=========================================================
EduIntel AI
Configuration File
=========================================================

This file contains all project-wide configuration values.
Change settings here instead of modifying generator files.
"""

from pathlib import Path

# ==========================================================
# Project Paths
# ==========================================================

BASE_DIR = Path(__file__).resolve().parent

OUTPUT_DIR = BASE_DIR / "output"
LOG_DIR = BASE_DIR / "logs"

OUTPUT_DIR.mkdir(exist_ok=True)
LOG_DIR.mkdir(exist_ok=True)

# ==========================================================
# Dataset Settings
# ==========================================================

NUMBER_OF_STUDENTS = 1000

RANDOM_SEED = 42

# ==========================================================
# Academic Settings
# ==========================================================

CLASSES = [str(i) for i in range(1, 13)]

SECTIONS = [
    "A",
    "B",
    "C",
    "D"
]

HOUSES = [
    "Red",
    "Blue",
    "Green",
    "Yellow"
]

# ==========================================================
# Student Information
# ==========================================================

GENDERS = [
    "Male",
    "Female"
]

BLOOD_GROUPS = [
    "A+",
    "A-",
    "B+",
    "B-",
    "AB+",
    "AB-",
    "O+",
    "O-"
]

STUDENT_STATUS = [
    "Active",
    "Inactive"
]

# ==========================================================
# Class → Age Mapping
# ==========================================================

CLASS_AGE_MAPPING = {
    "1": (6, 7),
    "2": (7, 8),
    "3": (8, 9),
    "4": (9, 10),
    "5": (10, 11),
    "6": (11, 12),
    "7": (12, 13),
    "8": (13, 14),
    "9": (14, 15),
    "10": (15, 16),
    "11": (16, 17),
    "12": (17, 18),
}

# ==========================================================
# Indian Cities
# ==========================================================

CITY_STATE_MAPPING = {
    "Delhi": "Delhi",
    "Jaipur": "Rajasthan",
    "Lucknow": "Uttar Pradesh",
    "Mumbai": "Maharashtra",
    "Pune": "Maharashtra",
    "Ahmedabad": "Gujarat",
    "Surat": "Gujarat",
    "Indore": "Madhya Pradesh",
    "Bhopal": "Madhya Pradesh",
    "Patna": "Bihar",
    "Ranchi": "Jharkhand",
    "Kolkata": "West Bengal",
    "Hyderabad": "Telangana",
    "Bengaluru": "Karnataka",
    "Chennai": "Tamil Nadu",
    "Kochi": "Kerala",
    "Chandigarh": "Chandigarh",
    "Noida": "Uttar Pradesh",
    "Gurugram": "Haryana",
    "Nagpur": "Maharashtra"
}

# ==========================================================
# Parent Occupations
# ==========================================================

OCCUPATIONS = [
    "Software Engineer",
    "Teacher",
    "Doctor",
    "Nurse",
    "Business Owner",
    "Government Employee",
    "Lawyer",
    "Farmer",
    "Police Officer",
    "Accountant",
    "Bank Manager",
    "Professor",
    "Civil Engineer",
    "Architect",
    "Data Scientist",
    "Electrician",
    "Mechanic",
    "Shop Owner",
    "Driver",
    "Chartered Accountant",
]

# ==========================================================
# Teacher Configuration
# ==========================================================

TEACHER_STATUS = [
    "Active",
    "Inactive"
]

QUALIFICATIONS = [
    "B.Ed",
    "M.Ed",
    "B.Sc",
    "M.Sc",
    "B.Tech",
    "M.Tech",
    "MCA",
    "MBA",
    "MA",
    "PhD"
]

DEPARTMENTS = [
    "Mathematics",
    "Science",
    "English",
    "Hindi",
    "Social Science",
    "Computer Science",
    "Physical Education",
    "Arts",
    "Commerce"
]

SUBJECTS = {
    "Mathematics": [
        "Mathematics"
    ],

    "Science": [
        "Physics",
        "Chemistry",
        "Biology"
    ],

    "English": [
        "English"
    ],

    "Hindi": [
        "Hindi"
    ],

    "Social Science": [
        "History",
        "Geography",
        "Political Science",
        "Economics"
    ],

    "Computer Science": [
        "Computer Science",
        "Information Technology"
    ],

    "Physical Education": [
        "Physical Education"
    ],

    "Arts": [
        "Drawing",
        "Music"
    ],

    "Commerce": [
        "Accountancy",
        "Business Studies"
    ]
}

# ==========================================================
# Attendance Configuration
# ==========================================================

ATTENDANCE_STATUS = [
    "Present",
    "Absent",
    "Leave",
    "Late"
]

WORKING_DAYS = 220

# ==========================================================
# Fees Configuration
# ==========================================================

ACADEMIC_YEAR = "2026-27"

PAYMENT_MODES = [
    "UPI",
    "Cash",
    "Credit Card",
    "Debit Card",
    "Net Banking"
]

PAYMENT_STATUS = [
    "Paid",
    "Partial",
    "Pending"
]

TOTAL_FEE_RANGE = (
    30000,
    120000
)

SCHOLARSHIP_OPTIONS = [
    0,
    10,
    25,
    50
]

LATE_FEE_RANGE = (
    0,
    5000
)

# ==========================================================
# Exam Configuration
# ==========================================================

EXAM_TYPES = [
    "Unit Test",
    "Mid Term",
    "Final Exam"
]

# ==========================================================
# Timetable Configuration
# ==========================================================

WEEKDAYS = [
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday"
]

PERIODS = [
    "Period 1",
    "Period 2",
    "Period 3",
    "Period 4",
    "Lunch Break",
    "Period 5",
    "Period 6",
    "Period 7",
    "Period 8"
]

SUBJECTS = [
    "English",
    "Hindi",
    "Mathematics",
    "Science",
    "Social Science",
    "Computer"
]