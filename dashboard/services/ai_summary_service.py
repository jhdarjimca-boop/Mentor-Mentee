def generate_summary(
    students,
    attendance,
    counselling,
    fees
):

    summary = []

    # --------------------------
    # Low Attendance
    # --------------------------

    if not attendance.empty:

        low = attendance[
            attendance["Attendance %"] < 75
        ]

        summary.append(
            f"• {len(low)} students have attendance below 75%."
        )

    # --------------------------
    # Open Counselling
    # --------------------------

    if not counselling.empty:

        open_cases = counselling[
            counselling["Status"] == "Open"
        ]

        summary.append(
            f"• {len(open_cases)} counselling cases are open."
        )

    # --------------------------
    # Pending Fees
    # --------------------------

    if not fees.empty:

        pending = fees[
            fees["Payment Status"] == "Pending"
        ]

        summary.append(
            f"• {len(pending)} students have pending fees."
        )

    # --------------------------
    # Total Students
    # --------------------------

    summary.append(
        f"• Total Active Students : {len(students)}"
    )

    # --------------------------
    # Recommendation
    # --------------------------

    recommendation = []

    if not attendance.empty:

        if len(
            attendance[
                attendance["Attendance %"] < 75
            ]
        ) > 0:

            recommendation.append(
                "Contact students with low attendance."
            )

    if not fees.empty:

        if len(
            fees[
                fees["Payment Status"] == "Pending"
            ]
        ) > 0:

            recommendation.append(
                "Follow up on pending fees."
            )

    if not counselling.empty:

        if len(
            counselling[
                counselling["Status"] == "Open"
            ]
        ) > 0:

            recommendation.append(
                "Close pending counselling cases."
            )

    return summary, recommendation