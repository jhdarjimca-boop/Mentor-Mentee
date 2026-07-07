import pandas as pd


class StudentService:

    def __init__(self, students_df):

        self.students = students_df.copy()

    # -------------------------
    # Basic Information
    # -------------------------

    def total_students(self):
        return len(self.students)

    def total_semesters(self):

        if "Semester" not in self.students.columns:
            return 0

        return self.students["Semester"].nunique()

    # -------------------------
    # Search
    # -------------------------

    def search(self, keyword):

        if keyword == "":
            return self.students

        return self.students[
            self.students["Student Name"]
            .astype(str)
            .str.contains(keyword, case=False, na=False)
        ]

    # -------------------------
    # Filters
    # -------------------------

    def semester_filter(self, semester):

        if semester == "All":
            return self.students

        return self.students[
            self.students["Semester"].astype(str) == str(semester)
        ]

    def status_filter(self, status):

        if status == "All":
            return self.students

        return self.students[
            self.students["Status"] == status
        ]

    # -------------------------
    # Student Profile
    # -------------------------

    def get_student(self, student_name):

        student = self.students[
            self.students["Student Name"] == student_name
        ]

        if student.empty:
            return None

        return student.iloc[0]