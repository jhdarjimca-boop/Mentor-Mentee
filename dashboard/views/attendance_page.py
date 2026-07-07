import streamlit as st
from components.filter_bar import show_filter_bar
from charts_attendance import (
    attendance_percentage_chart,
    attendance_status_chart
)


def show_attendance_page(attendance):

    st.title("📅 Attendance Dashboard")

    st.markdown("---")

    if attendance.empty:

        st.warning("No Attendance Data Found")

        return

    # ==========================
    # Search
    # ==========================

    filtered = show_filter_bar(attendance)
    # ==========================
    # KPI
    # ==========================

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Records",
        len(filtered)
    )

    c2.metric(
        "Below 75%",
        len(filtered[
            filtered["Attendance %"] < 75
        ])
    )

    c3.metric(
        "Open Cases",
        len(filtered[
            filtered["Status"] == "Open"
        ])
    )

    c4.metric(
        "Student Contacted",
        len(filtered[
            filtered["Student Contacted"] == "Yes"
        ])
    )

    st.markdown("---")

    # ==========================
    # Charts
    # ==========================

    col1, col2 = st.columns(2)

    with col1:

        fig = attendance_percentage_chart(filtered)

        if fig:
            st.plotly_chart(
                fig,
                use_container_width=True
            )

    with col2:

        fig = attendance_status_chart(filtered)

        if fig:
            st.plotly_chart(
                fig,
                use_container_width=True
            )

    st.markdown("---")

    st.subheader("Attendance Records")

    st.dataframe(
        filtered,
        use_container_width=True,
        hide_index=True
    )