import sys
from pathlib import Path
import pandas as pd

# Root Folder Path Add કરો
ROOT = Path(__file__).resolve().parent.parent
sys.path.append(str(ROOT))

# Existing Google Sheet File Import કરો
from google_sheet import (
    students_sheet,
    mentor_log,
    attendance_sheet,
    counselling_sheet,
    application_sheet,
    progress_sheet,
    development_sheet,
    fees_sheet,
    users_sheet
)


def get_students():
    return pd.DataFrame(students_sheet.get_all_records())


def get_mentor_log():
    return pd.DataFrame(mentor_log.get_all_records())


def get_attendance():
    return pd.DataFrame(attendance_sheet.get_all_records())


def get_counselling():
    return pd.DataFrame(counselling_sheet.get_all_records())


def get_applications():
    return pd.DataFrame(application_sheet.get_all_records())


def get_progress():
    return pd.DataFrame(progress_sheet.get_all_records())


def get_development():
    return pd.DataFrame(development_sheet.get_all_records())


def get_fees():
    return pd.DataFrame(fees_sheet.get_all_records())

# ==========================
# Users
# ==========================

def get_users():

    return pd.DataFrame(
        users_sheet.get_all_records()
    )