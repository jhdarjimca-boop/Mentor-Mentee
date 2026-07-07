import streamlit as st

from components.filter_bar import show_filter_bar

from charts_academic import (
    performance_chart,
    marks_chart
)


def show_academic_page(progress):

    st.title("📈 Academic Dashboard")

    st.markdown("---")

    if progress.empty:
        st.warning("No Academic Records Found")
        return

    filtered = show_filter_bar(progress)

    total = len(filtered)

    excellent = len(
        filtered[
            filtered["Performance"] == "Excellent"
        ]
    )

    good = len(
        filtered[
            filtered["Performance"] == "Good"
        ]
    )

    average = len(
        filtered[
            filtered["Performance"] == "Average"
        ]
    )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Students", total)
    c2.metric("Excellent", excellent)
    c3.metric("Good", good)
    c4.metric("Average", average)

    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:

        fig = performance_chart(filtered)

        if fig:
            st.plotly_chart(
                fig,
                use_container_width=True
            )

    with col2:

        fig = marks_chart(filtered)

        if fig:
            st.plotly_chart(
                fig,
                use_container_width=True
            )

    st.markdown("---")

    st.subheader("Academic Records")

    st.dataframe(
        filtered,
        use_container_width=True,
        hide_index=True
    )