import streamlit as st

from charts import (
    category_chart,
    category_pie_chart
)

from components.recent_logs import show_recent_logs
from components.attention_students import show_attention_students
from components.todays_followups import show_todays_followups
from components.ai_summary_card import show_ai_summary
from components.kpi_cards import show_kpi_cards
def show_dashboard(

    students,
    mentor,
    attendance,
    counselling,
    applications,
    progress,
    development,
    fees

):

    st.title("🎓 Mentor AI Dashboard")

    st.markdown("---")

    # KPI

    show_kpi_cards(
    students,
    mentor,
    attendance,
    counselling,
    applications,
    progress,
    development,
    fees
)

    st.markdown("---")

    chart1, chart2 = st.columns(2)

    with chart1:

        fig = category_chart(mentor)

        if fig:
            st.plotly_chart(fig, use_container_width=True)

    with chart2:

        fig = category_pie_chart(mentor)

        if fig:
            st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")

    show_recent_logs(mentor)
    st.markdown("---")

    show_attention_students(
        attendance,
        fees
    )
    st.markdown("---")

    show_todays_followups(
        mentor,
        attendance,
        counselling,
        fees
    )
    st.markdown("---")

    show_ai_summary(
        students,
        attendance,
        counselling,
        fees
    )