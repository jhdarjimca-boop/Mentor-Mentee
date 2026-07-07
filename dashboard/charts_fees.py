import plotly.express as px


def payment_status_chart(fees_df):

    if fees_df.empty:
        return None

    status = fees_df["Payment Status"].value_counts()

    fig = px.pie(
        values=status.values,
        names=status.index,
        title="Payment Status"
    )

    return fig


def semester_fee_chart(fees_df):

    if fees_df.empty:
        return None

    if "Semester" not in fees_df.columns:
        return None

    semester = (
        fees_df.groupby("Semester")["Amount"]
        .sum()
        .reset_index()
    )

    fig = px.bar(
        semester,
        x="Semester",
        y="Amount",
        title="Semester Wise Fees"
    )

    return fig