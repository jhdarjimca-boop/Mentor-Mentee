import streamlit as st


def show_recent_logs(mentor_df):

    st.subheader("📝 Recent Mentor Logs")

    if mentor_df.empty:

        st.warning("No Mentor Logs Found")

        return

    display_columns = [
        "Date",
        "Student Name",
        "Category",
        "Action",
        "Status"
    ]

    available_columns = [
        col for col in display_columns
        if col in mentor_df.columns
    ]

    recent_logs = mentor_df.sort_values(
        by="Date",
        ascending=False
    )

    st.dataframe(
        recent_logs[available_columns],
        use_container_width=True,
        hide_index=True
    )