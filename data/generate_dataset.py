import pandas as pd
import random

rows = []

for _ in range(250):
    attendance = random.randint(40, 100)
    study_hours = random.randint(1, 6)
    internal_marks = random.randint(35, 90)
    assignment_score = random.randint(40, 95)
    previous_gpa = round(random.uniform(5.0, 9.5), 1)

    final_score = (
        attendance * 0.2 +
        study_hours * 5 +
        internal_marks * 0.3 +
        assignment_score * 0.25 +
        previous_gpa * 3
    )

    final_score = min(100, int(final_score))

    rows.append([
        attendance,
        study_hours,
        internal_marks,
        assignment_score,
        previous_gpa,
        final_score
    ])

df = pd.DataFrame(rows, columns=[
    "attendance",
    "study_hours",
    "internal_marks",
    "assignment_score",
    "previous_gpa",
    "final_score"
])

df.to_csv("student_data.csv", index=False)
print("Dataset generated successfully")
