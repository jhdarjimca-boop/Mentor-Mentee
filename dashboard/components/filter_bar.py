import streamlit as st


def show_filter_bar(df, student_column="Student Name"):

    col1, col2 = st.columns(2)

    with col1:
        search = st.text_input(
            "🔍 Search Student"
        )

    with col2:

        if student_column in df.columns:

            students = sorted(
                df[student_column]
                .dropna()
                .astype(str)
                .unique()
                .tolist()
            )

            selected_student = st.selectbox(
                "👨‍🎓 Student",
                ["All"] + students
            )

        else:

            selected_student = "All"

    filtered = df.copy()

    if search:

        filtered = filtered[
            filtered[student_column]
            .astype(str)
            .str.contains(search, case=False)
        ]

    if selected_student != "All":

        filtered = filtered[
            filtered[student_column]
            == selected_student
        ]

    return filtered