import streamlit as st


def attendance_summary(attendance_df):

    if attendance_df.empty:
        st.info("No Attendance Records")
        return

    latest = attendance_df.iloc[-1]

    percentage = float(latest["Attendance %"])

    if percentage >= 75:
        st.success(f"Attendance : {percentage}% ✅")

    elif percentage >= 60:
        st.warning(f"Attendance : {percentage}% ⚠")

    else:
        st.error(f"Attendance : {percentage}% 🚨")

    st.dataframe(
        attendance_df,
        use_container_width=True,
        hide_index=True
    )


def fee_summary(fees_df):

    if fees_df.empty:
        st.info("No Fee Records")
        return

    pending = fees_df[
        fees_df["Payment Status"] == "Pending"
    ]

    st.metric(
        "Pending Fees",
        len(pending)
    )

    st.dataframe(
        fees_df,
        use_container_width=True,
        hide_index=True
    )


def show_student_tabs(profile):

    tabs = st.tabs(
        [
            "👤 Profile",
            "📝 Mentor Logs",
            "📅 Attendance",
            "🎯 Counselling",
            "📄 Applications",
            "📈 Academic",
            "🏆 Activities",
            "💰 Fees"
        ]
    )

    with tabs[0]:
        st.success("Student Profile shown above.")

    with tabs[1]:

        mentor = profile["mentor"]

        if mentor.empty:
            st.info("No Mentor Logs")
        else:
            st.dataframe(
                mentor,
                use_container_width=True,
                hide_index=True
            )

    with tabs[2]:

        attendance_summary(
            profile["attendance"]
        )

    with tabs[3]:

        counselling = profile["counselling"]

        if counselling.empty:
            st.info("No Counselling Records")
        else:
            st.dataframe(
                counselling,
                use_container_width=True,
                hide_index=True
            )

    with tabs[4]:

        applications = profile["applications"]

        if applications.empty:
            st.info("No Applications")
        else:
            st.dataframe(
                applications,
                use_container_width=True,
                hide_index=True
            )

    with tabs[5]:

        progress = profile["progress"]

        if progress.empty:
            st.info("No Academic Records")
        else:
            st.dataframe(
                progress,
                use_container_width=True,
                hide_index=True
            )

    with tabs[6]:

        activities = profile["activities"]

        if activities.empty:
            st.info("No Activities")
        else:
            st.dataframe(
                activities,
                use_container_width=True,
                hide_index=True
            )

    with tabs[7]:

        fee_summary(
            profile["fees"]
        )