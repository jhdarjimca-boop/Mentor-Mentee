import streamlit as st


def show_attention_students(attendance, fees):

    st.subheader("🚨 Students Needing Attention")

    attention = []

    # -------------------------
    # Attendance < 75%
    # -------------------------

    if not attendance.empty:

        low_attendance = attendance[
            attendance["Attendance %"] < 75
        ]

        for _, row in low_attendance.iterrows():

            attention.append({
                "Student Name": row["Student Name"],
                "Issue": "Low Attendance",
                "Status": row["Status"]
            })

    # -------------------------
    # Pending Fees
    # -------------------------

    if not fees.empty:

        pending = fees[
            fees["Payment Status"] == "Pending"
        ]

        for _, row in pending.iterrows():

            attention.append({
                "Student Name": row["Student Name"],
                "Issue": "Pending Fees",
                "Status": row["Payment Status"]
            })

    if len(attention) == 0:

        st.success("🎉 No Students Need Attention")

        return

    st.dataframe(
        attention,
        use_container_width=True,
        hide_index=True
    )