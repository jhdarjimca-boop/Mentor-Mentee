import streamlit as st

from components.filter_bar import show_filter_bar

from charts_counselling import (
    counselling_status_chart,
    counselling_type_chart
)


def show_counselling_page(counselling):

    st.title("🎯 Counselling Dashboard")

    st.markdown("---")

    if counselling.empty:
        st.warning("No Counselling Records Found")
        return

    filtered = show_filter_bar(counselling)

    total = len(filtered)

    open_cases = len(
        filtered[
            filtered["Status"] == "Open"
        ]
    )

    closed_cases = len(
        filtered[
            filtered["Status"] == "Closed"
        ]
    )

    c1, c2, c3 = st.columns(3)

    c1.metric("Total Sessions", total)
    c2.metric("Open Cases", open_cases)
    c3.metric("Closed Cases", closed_cases)

    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:

        fig = counselling_status_chart(filtered)

        if fig:
            st.plotly_chart(
                fig,
                use_container_width=True
            )

    with col2:

        fig = counselling_type_chart(filtered)

        if fig:
            st.plotly_chart(
                fig,
                use_container_width=True
            )

    st.markdown("---")

    st.subheader("Counselling Records")

    st.dataframe(
        filtered,
        use_container_width=True,
        hide_index=True
    )