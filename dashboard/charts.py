import plotly.express as px
import pandas as pd


def category_chart(mentor_df):

    if mentor_df.empty:
        return None

    if "Category" not in mentor_df.columns:
        return None

    chart_data = (
        mentor_df["Category"]
        .value_counts()
        .reset_index()
    )

    chart_data.columns = ["Category", "Count"]

    fig = px.bar(
        chart_data,
        x="Category",
        y="Count",
        text="Count",
        title="Mentor Activity by Category"
    )

    fig.update_layout(
        xaxis_title="Category",
        yaxis_title="Total Records",
        height=450
    )

    return fig


def category_pie_chart(mentor_df):

    if mentor_df.empty:
        return None

    if "Category" not in mentor_df.columns:
        return None

    chart_data = (
        mentor_df["Category"]
        .value_counts()
        .reset_index()
    )

    chart_data.columns = ["Category", "Count"]

    fig = px.pie(
        chart_data,
        names="Category",
        values="Count",
        hole=0.45,
        title="Category Distribution"
    )

    return fig