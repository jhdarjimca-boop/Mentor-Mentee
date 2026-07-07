import plotly.express as px


def attendance_status_chart(attendance_df):

    if attendance_df.empty:
        return None

    status_count = attendance_df["Status"].value_counts()

    fig = px.pie(
        values=status_count.values,
        names=status_count.index,
        title="Attendance Status"
    )

    return fig


def attendance_percentage_chart(attendance_df):

    if attendance_df.empty:
        return None

    fig = px.bar(
        attendance_df,
        x="Student Name",
        y="Attendance %",
        color="Attendance %",
        title="Attendance Percentage"
    )

    return fig