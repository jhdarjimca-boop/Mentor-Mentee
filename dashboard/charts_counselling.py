import plotly.express as px


def counselling_status_chart(df):

    if df.empty:
        return None

    status = df["Status"].value_counts().reset_index()
    status.columns = ["Status", "Count"]

    fig = px.pie(
        status,
        names="Status",
        values="Count",
        title="Counselling Status"
    )

    return fig


def counselling_type_chart(df):

    if df.empty:
        return None

    if "Type" not in df.columns:
        return None

    data = df["Type"].value_counts().reset_index()
    data.columns = ["Type", "Count"]

    fig = px.bar(
        data,
        x="Type",
        y="Count",
        title="Counselling Type"
    )

    return fig