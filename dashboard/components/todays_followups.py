import streamlit as st
import pandas as pd


def show_todays_followups(
    mentor,
    attendance,
    counselling,
    fees
):

    st.subheader("📅 Today's Follow-ups")

    today = pd.Timestamp.today().normalize()

    followups = []

    datasets = [
        mentor,
        attendance,
        counselling,
        fees
    ]

    for df in datasets:

        if df.empty:
            continue

        if "Follow-up Date" not in df.columns:
            continue

        temp = df.copy()

        temp["Follow-up Date"] = pd.to_datetime(
            temp["Follow-up Date"],
            errors="coerce",
            dayfirst=True
        )

        temp = temp[
            temp["Follow-up Date"] == today
        ]

        if not temp.empty:
            followups.append(temp)

    if len(followups) == 0:

        st.success("✅ No Follow-ups for Today")

        return

    result = pd.concat(
        followups,
        ignore_index=True
    )

    display_cols = [
        col for col in [
            "Student Name",
            "Category",
            "Reason",
            "Follow-up Date",
            "Status"
        ]
        if col in result.columns
    ]

    st.dataframe(
        result[display_cols],
        use_container_width=True,
        hide_index=True
    )