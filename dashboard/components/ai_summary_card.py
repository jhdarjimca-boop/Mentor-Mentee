import streamlit as st

from services.ai_summary_service import (
    generate_summary
)


def show_ai_summary(
    students,
    attendance,
    counselling,
    fees
):

    st.subheader("🤖 AI Mentor Summary")

    summary, recommendation = generate_summary(
        students,
        attendance,
        counselling,
        fees
    )

    st.info("\n".join(summary))

    st.success("### Recommendation")

    for item in recommendation:

        st.write("✅", item)