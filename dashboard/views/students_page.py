import streamlit as st

from services.student_service import StudentService
from services.profile_service import StudentProfileService

from components.student_card import show_student_card
from components.student_tabs import show_student_tabs


def show_students_page(
    students,
    mentor,
    attendance,
    counselling,
    applications,
    progress,
    development,
    fees
):

    student_service = StudentService(students)

    profile_service = StudentProfileService(
        mentor,
        attendance,
        counselling,
        applications,
        progress,
        development,
        fees
    )

    st.title("👨‍🎓 Students")

    st.markdown("---")

    # ==========================
    # Summary
    # ==========================

    c1, c2 = st.columns(2)

    with c1:
        st.metric(
            "Total Students",
            student_service.total_students()
        )

    with c2:
        st.metric(
            "Semesters",
            student_service.total_semesters()
        )

    st.markdown("---")

    # ==========================
    # Search
    # ==========================

    search = st.text_input(
        "🔍 Search Student"
    )

    filtered = student_service.search(search)

    if filtered.empty:

        st.warning("No Student Found")

        return

    st.dataframe(
        filtered,
        use_container_width=True,
        hide_index=True
    )

    st.markdown("---")

    # ==========================
    # Student Selection
    # ==========================

    student_name = st.selectbox(
        "Select Student",
        filtered["Student Name"].tolist()
    )

    student = filtered[
        filtered["Student Name"] == student_name
    ].iloc[0]

    # ==========================
    # Student Card
    # ==========================

    show_student_card(student)

    st.markdown("---")

    # ==========================
    # Student Complete Profile
    # ==========================

    profile = profile_service.get_profile(student_name)

    st.write("Selected Student")
    st.write(student_name)

    st.write("Mentor Student Names")
    st.write(mentor["Student Name"].tolist())

    st.write("Filtered Mentor Data")
    st.dataframe(profile["mentor"])
    show_student_tabs(profile)