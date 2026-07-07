import streamlit as st


def show_sidebar():

    st.sidebar.title("🎓 Mentor AI")

    role = st.session_state.get("role", "Mentor")

    if role == "Admin":

        pages = [
            "Dashboard",
            "Students",
            "Attendance",
            "Counselling",
            "Applications",
            "Academic",
            "Activities",
            "Fees",
            "Users",
            "Reports",
            "Settings",
            " AI Assistant"
        ]

    else:

        pages = [
            "Dashboard",
            "Students",
            "Attendance",
            "Counselling",
            "Applications",
            "Academic",
            "Activities",
            "Fees"
        ]

    page = st.sidebar.radio(
        "Navigation",
        pages
    )

    return page