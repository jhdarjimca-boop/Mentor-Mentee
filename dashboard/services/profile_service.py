class StudentProfileService:

    def __init__(
        self,
        mentor_df,
        attendance_df,
        counselling_df,
        application_df,
        progress_df,
        development_df,
        fees_df
    ):

        self.mentor = mentor_df
        self.attendance = attendance_df
        self.counselling = counselling_df
        self.application = application_df
        self.progress = progress_df
        self.development = development_df
        self.fees = fees_df

    def filter_data(self, dataframe, student_name):

        if dataframe.empty:
            return dataframe

        if "Student Name" not in dataframe.columns:
            return dataframe.iloc[0:0]

        return dataframe[
            dataframe["Student Name"]
            .astype(str)
            .str.strip()
            .str.upper()
            ==
            str(student_name)
            .strip()
            .upper()
        ]

    def get_profile(self, student_name):

        return {
            "mentor": self.filter_data(self.mentor, student_name),
            "attendance": self.filter_data(self.attendance, student_name),
            "counselling": self.filter_data(self.counselling, student_name),
            "applications": self.filter_data(self.application, student_name),
            "progress": self.filter_data(self.progress, student_name),
            "activities": self.filter_data(self.development, student_name),
            "fees": self.filter_data(self.fees, student_name),
        }