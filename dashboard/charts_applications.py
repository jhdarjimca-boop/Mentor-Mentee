import plotly.express as px


def application_status_chart(df):

    if df.empty:
        return None

    data = df["Status"].value_counts().reset_index()
    data.columns = ["Status", "Count"]

    fig = px.pie(
        data,
        names="Status",
        values="Count",
        title="Application Status"
    )

    return fig


def application_type_chart(df):

    if df.empty:
        return None

    data = df["Application Type"].value_counts().reset_index()
    data.columns = ["Application Type", "Count"]

    fig = px.bar(
        data,
        x="Application Type",
        y="Count",
        title="Application Types"
    )

    return fig