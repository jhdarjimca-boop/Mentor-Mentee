import streamlit as st


def show_kpi_cards(
    students,
    mentor,
    attendance,
    counselling,
    applications,
    progress,
    development,
    fees
):

    cards = [
        ("👨‍🎓 Students", len(students)),
        ("📝 Mentor Logs", len(mentor)),
        ("📅 Attendance", len(attendance)),
        ("🎯 Counselling", len(counselling)),
        ("📄 Applications", len(applications)),
        ("📈 Academic", len(progress)),
        ("🏆 Activities", len(development)),
        ("💰 Fees", len(fees)),
    ]

    cols = st.columns(4)

    for i, (title, value) in enumerate(cards):

        with cols[i % 4]:

            st.metric(
                label=title,
                value=value
            )