import streamlit as st

from components.filter_bar import show_filter_bar

from charts_applications import (
    application_status_chart,
    application_type_chart
)


def show_applications_page(applications):

    st.title("📄 Applications Dashboard")

    st.markdown("---")

    if applications.empty:
        st.warning("No Application Records Found")
        return

    filtered = show_filter_bar(applications)

    total = len(filtered)

    approved = len(
        filtered[
            filtered["Status"] == "Approved"
        ]
    )

    pending = len(
        filtered[
            filtered["Status"] == "Pending"
        ]
    )

    rejected = len(
        filtered[
            filtered["Status"] == "Rejected"
        ]
    )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Applications", total)
    c2.metric("Approved", approved)
    c3.metric("Pending", pending)
    c4.metric("Rejected", rejected)

    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:

        fig = application_status_chart(filtered)

        if fig:
            st.plotly_chart(
                fig,
                use_container_width=True
            )

    with col2:

        fig = application_type_chart(filtered)

        if fig:
            st.plotly_chart(
                fig,
                use_container_width=True
            )

    st.markdown("---")

    st.subheader("Application Records")

    st.dataframe(
        filtered,
        use_container_width=True,
        hide_index=True
    )