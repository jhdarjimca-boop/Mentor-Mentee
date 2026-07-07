import os
import gspread

from dotenv import load_dotenv
from google.oauth2.service_account import Credentials

load_dotenv()

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive"
]

creds = Credentials.from_service_account_file(
    "credentials/service_account.json",
    scopes=SCOPES
)

client = gspread.authorize(creds)

spreadsheet = client.open_by_key(
    os.getenv("GOOGLE_SHEET_ID")
)

mentor_log = spreadsheet.worksheet("Mentor_Log")
attendance_sheet = spreadsheet.worksheet("Attendance")
counselling_sheet = spreadsheet.worksheet("Counselling")
application_sheet = spreadsheet.worksheet("Applications")
progress_sheet = spreadsheet.worksheet("Progress")
development_sheet = spreadsheet.worksheet("Student_Development")
fees_sheet = spreadsheet.worksheet("Fees")
students_sheet = spreadsheet.worksheet("Students")
users_sheet = spreadsheet.worksheet("Users")
def test_connection():
    print("✅ Google Sheet Connected Successfully")
    print("Sheet Name :", spreadsheet.title)
    print("Worksheet :", mentor_log.title)

def add_log(data):

    mentor_log.append_row([
        data.get("date", ""),
        data.get("student_name", ""),
        data.get("category", ""),
        data.get("action", ""),
        data.get("notes", ""),
        data.get("follow_up_date", ""),
        data.get("status", "")
    ])

    print("\n✅ Record Added Successfully.")

def add_attendance(data):

    attendance_sheet.append_row([
    data.get("date",""),
    data.get("student_name",""),
    data.get("attendance_percentage",""),
    data.get("reason",""),
    data.get("student_contacted",""),
    data.get("parent_contacted",""),
    data.get("communication_mode",""),
    data.get("action_taken",""),   # <-- અહીં ફેરફાર
    data.get("follow_up_date",""),
    data.get("status","")
])

    print("✅ Attendance Record Added")

def add_counselling(data):

    counselling_sheet.append_row([
        data.get("date",""),
        data.get("student_name",""),
        data.get("counselling_type",""),
        data.get("reason",""),
        data.get("discussion",""),
        data.get("outcome",""),
        data.get("status","")
    ])

    print("✅ Counselling Record Added")

def add_application(data):

    application_sheet.append_row([
        data.get("date",""),
        data.get("student_name",""),
        data.get("application_type",""),
        data.get("reason",""),
        data.get("status",""),
        data.get("remarks","")
    ])

    print("✅ Application Record Added")

def add_progress(data):

    progress_sheet.append_row([
        data.get("examination",""),
        data.get("student_name",""),
        data.get("internal_marks",""),
        data.get("attendance_percentage",""),
        data.get("assignment_status",""),
        data.get("performance",""),
        data.get("mentor_remarks","")
    ])

    print("✅ Progress Record Added")

def add_student_development(data):

    development_sheet.append_row([
        data.get("date",""),
        data.get("student_name",""),
        data.get("activity_name",""),
        data.get("participation",""),
        data.get("achievement",""),
        data.get("development_remarks","")
    ])

    print("✅ Student Development Record Added")

def add_fees(data):

    fees_sheet.append_row([

        data.get("date",""),
        data.get("student_name",""),
        data.get("semester",""),
        data.get("fee_type",""),
        data.get("amount",""),
        data.get("due_date",""),
        data.get("payment_status",""),
        data.get("reason",""),
        data.get("mentor_action",""),
        data.get("follow_up_date",""),
        data.get("fee_remarks","")

    ])

    print("✅ Fees Record Added")

def save_record(data):

    # સૌપ્રથમ Mentor_Log માં Entry કરો
    student = find_student(data.get("student_name", ""))
    if student is None:
        print("❌ Student Not Found :", data.get("student_name", ""))
        return
    print("\n✅ Student Found")
    print("Student ID :", student["Student ID"])
    print("Semester :", student["Semester"])
    print("Mobile :", student["Mobile"])
    print("Status :", student["Status"])
    add_log(data)

    category = data.get("category", "").strip().title()

    if category == "attendance":
        add_attendance(data)

    elif category == "counselling":
        add_counselling(data)

    elif category == "application":
        add_application(data)

    elif category == "academic":
        add_progress(data)

    elif category == "activity":
        add_student_development(data)

    elif category == "fees":
        add_fees(data)

    else:
        print("⚠ Unknown Category :", category)

def find_student(student_name):

    records = students_sheet.get_all_records()

    for student in records:

        if student["Student Name"].strip().upper() == student_name.strip().upper():

            return student

    return None
# ==========================================
# Student History Configuration
# ==========================================

HISTORY_SHEETS = [

    {
        "title": "Mentor Log",
        "worksheet": mentor_log,
        "student_column": "Student",
        "fields": [
            "Date",
            "Category",
            "Action",
            "Notes",
            "Status"
        ]
    },

    {
        "title": "Attendance",
        "worksheet": attendance_sheet,
        "student_column": "Student Name",
        "fields": [
            "Date",
            "Attendance %",
            "Reason",
            "Action Taken",
            "Follow-up Date",
            "Status"
        ]
    },

    {
        "title": "Counselling",
        "worksheet": counselling_sheet,
        "student_column": "Student Name",
        "fields": [
            "Date",
            "Type",
            "Reason",
            "Discussion",
            "Outcome",
            "Status"
        ]
    },

    {
        "title": "Applications",
        "worksheet": application_sheet,
        "student_column": "Student Name",
        "fields": [
            "Date Received",
            "Application Type",
            "Reason",
            "Status",
            "Remarks"
        ]
    },

    {
        "title": "Progress",
        "worksheet": progress_sheet,
        "student_column": "Student Name",
        "fields": [
            "Examination",
            "Internal Marks",
            "Attendance (%)",
            "Assignment Status",
            "Performance",
            "Mentor Remarks"
        ]
    },

    {
        "title": "Student Development",
        "worksheet": development_sheet,
        "student_column": "Student Name",
        "fields": [
            "Date",
            "Activity / Workshop",
            "Participation",
            "Achievement",
            "Mentor Remarks"
        ]
    },

    {
        "title": "Fees",
        "worksheet": fees_sheet,
        "student_column": "Student Name",
        "fields": [
            "Date",
            "Semester",
            "Fee Type",
            "Amount",
            "Due Date",
            "Payment Status",
            "Reason",
            "Mentor Action",
            "Follow-up Date",
            "Remarks"
        ]
    }

]

def get_student_history(student_name):

    student_name = student_name.strip().upper()

    print("\n" + "=" * 70)
    print("                    STUDENT HISTORY")
    print("=" * 70)
    print("Student :", student_name)

    history = []

    summary = {

        "Mentor Log":0,
        "Attendance":0,
        "Counselling":0,
        "Applications":0,
        "Progress":0,
        "Student Development":0,
        "Fees":0

    }

    # Read Every Sheet

    for sheet in HISTORY_SHEETS:

        records = sheet["worksheet"].get_all_records()

        for row in records:

            student = str(
                row.get(sheet["student_column"], "")
            ).strip().upper()

            if student != student_name:
                continue

            summary[sheet["title"]] += 1

            history.append({

                "sheet": sheet["title"],

                "fields": sheet["fields"],

                "record": row

            })

    if len(history) == 0:

        print("\n❌ No History Found.")

        return
     # ==========================================
    # Display History
    # ==========================================

    for item in history:

        print("\n" + "-" * 70)
        print(item["sheet"].upper())
        print("-" * 70)

        record = item["record"]

        for field in item["fields"]:

            value = record.get(field, "")

            if str(value).strip() != "":
                print(f"{field:<20}: {value}")

    # ==========================================
    # Summary
    # ==========================================

    print("\n" + "=" * 70)
    print("SUMMARY")
    print("=" * 70)

    print(f"Mentor Log           : {summary['Mentor Log']}")
    print(f"Attendance           : {summary['Attendance']}")
    print(f"Counselling          : {summary['Counselling']}")
    print(f"Applications         : {summary['Applications']}")
    print(f"Progress             : {summary['Progress']}")
    print(f"Student Development  : {summary['Student Development']}")
    print(f"Fees                 : {summary['Fees']}")

    print("=" * 70)