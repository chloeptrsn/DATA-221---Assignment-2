import pandas as pd

data_frame = pd.read_csv('student.csv')

filtered_data = data_frame[
    (data_frame["studytime"] >= 3) &
    (data_frame["internet"] == 1) &
    (data_frame["absences"] <= 5)
]

filtered_data.to_csv("high_engagement.csv", index = False)

student_grade_average = filtered_data["grade"].mean()

print(f"{len(filtered_data)} {student_grade_average}")
