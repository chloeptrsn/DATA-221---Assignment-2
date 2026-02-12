import pandas as pd

def grade_band(grade):
    if grade <= 9:
        return "Low"

    elif 10 <= grade <= 14:
        return "Medium"

    else:
        return "High"

data_frame = pd.read_csv('student.csv')

data_frame["grade_band"] = data_frame["grade"].apply(grade_band)

student_summary = []

for band, group in data_frame.groupby("grade_band"):
    number_of_students = len(group)
    average_absences = group["absences"].mean()
    students_with_internet_access = (group["internet"].sum() / number_of_students) * 100

    student_summary.append({
        "grade_band": band,
        "average_absences": average_absences,
        "students_with_internet_access": students_with_internet_access,
        "number_of_students": number_of_students
    })

data_frame_summary = pd.DataFrame(student_summary)

data_frame_summary.to_csv("student_bands.csv", index=False)
print(data_frame_summary)

