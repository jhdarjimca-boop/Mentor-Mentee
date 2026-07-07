import streamlit as st


def show_student_card(student):

    st.subheader("👨‍🎓 Student Profile")

    c1, c2 = st.columns(2)

    with c1:

        st.write("### Basic Details")

        fields = [

            "Student ID",
            "Student Name",
            "Semester",
            "Division",
            "Status"

        ]

        for field in fields:

            if field in student.index:

                st.write(f"**{field} :** {student[field]}")

    with c2:

        st.write("### Contact Details")

        fields = [

            "Mobile",
            "Parent Mobile",
            "Email",
            "Address"

        ]

        for field in fields:

            if field in student.index:

                st.write(f"**{field} :** {student[field]}")