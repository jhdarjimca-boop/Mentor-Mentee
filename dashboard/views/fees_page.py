import streamlit as st

from components.filter_bar import show_filter_bar

from charts_fees import (
    payment_status_chart,
    semester_fee_chart
)


def show_fees_page(fees):

    st.title("💰 Fees Dashboard")

    st.markdown("---")

    if fees.empty:
        st.warning("No Fee Records Found")
        return

    filtered = show_filter_bar(fees)

    total_amount = filtered["Amount"].sum()

    pending = filtered[
        filtered["Payment Status"] == "Pending"
    ]

    paid = filtered[
        filtered["Payment Status"] == "Paid"
    ]

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Total Amount",
        f"₹ {total_amount:,.0f}"
    )

    c2.metric(
        "Pending",
        len(pending)
    )

    c3.metric(
        "Paid",
        len(paid)
    )

    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:

        fig = payment_status_chart(filtered)

        if fig:
            st.plotly_chart(
                fig,
                use_container_width=True
            )

    with col2:

        fig = semester_fee_chart(filtered)

        if fig:
            st.plotly_chart(
                fig,
                use_container_width=True
            )

    st.markdown("---")

    st.subheader("Fee Records")

    st.dataframe(
        filtered,
        use_container_width=True,
        hide_index=True
    )