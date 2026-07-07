import plotly.express as px


def performance_chart(df):

    if df.empty:
        return None

    data = df["Performance"].value_counts().reset_index()
    data.columns = ["Performance", "Count"]

    fig = px.pie(
        data,
        names="Performance",
        values="Count",
        title="Performance Distribution"
    )

    return fig


def marks_chart(df):

    if df.empty:
        return None

    fig = px.bar(
        df,
        x="Student Name",
        y="Internal Marks",
        color="Internal Marks",
        title="Internal Marks"
    )

    return fig