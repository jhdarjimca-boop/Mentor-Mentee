import streamlit as st

from data import (
    get_students,
    get_mentor_log,
    get_attendance,
    get_counselling,
    get_applications,
    get_progress,
    get_development,
    get_fees
)

from sidebar import show_sidebar
from views.students_page import show_students_page
from views.dashboard_page import show_dashboard
from views.attendance_page import show_attendance_page
from views.fees_page import show_fees_page
from views.counselling_page import show_counselling_page
from views.applications_page import show_applications_page
from views.academic_page import show_academic_page
from theme import apply_theme
from auth.login import login
from auth.logout import logout
from views.ai_page import show_ai_page
# ==========================================
# Page Configuration
# ==========================================

st.set_page_config(
    page_title="Mentor AI Dashboard",
    page_icon="🎓",
    layout="wide"
)
apply_theme()

if "logged_in" not in st.session_state:

    st.session_state["logged_in"] = False
if not st.session_state["logged_in"]:

    login()

    st.stop()
# ==========================================
# Load Data
# ==========================================

students = get_students()
mentor = get_mentor_log()
attendance = get_attendance()
counselling = get_counselling()
applications = get_applications()
progress = get_progress()
development = get_development()
fees = get_fees()

# ==========================================
# Sidebar
# ==========================================

page = show_sidebar()
logout()

st.sidebar.markdown("---")

st.sidebar.write(
    f"👤 {st.session_state['mentor_name']}"
)

st.sidebar.write(
    f"🎓 {st.session_state['role']}"
)
# ==========================================
# Navigation
# ==========================================

if page == "Dashboard":

    show_dashboard(
        students,
        mentor,
        attendance,
        counselling,
        applications,
        progress,
        development,
        fees
    )

elif page == "Students":

    show_students_page(
    students,
    mentor,
    attendance,
    counselling,
    applications,
    progress,
    development,
    fees
)

elif page == "Attendance":

    show_attendance_page(attendance)

elif page == "Counselling":

    show_counselling_page(counselling)

elif page == "Applications":

    show_applications_page(applications)

elif page == "Academic":

    show_academic_page(progress)

elif page == "Activities":

    st.title("🏆 Activities")

    st.info("Activities Page Coming Soon...")
elif page == "Users":

    st.title("👥 Users")

    st.info("Users Management Coming Soon...")


elif page == "Reports":

    st.title("📄 Reports")

    st.info("Reports Coming Soon...")


elif page == "Settings":

    st.title("⚙️ Settings")

    st.info("Settings Coming Soon...")

elif page == "Fees":

    show_fees_page(fees)
elif page == "AI Assistant":

    show_ai_page()