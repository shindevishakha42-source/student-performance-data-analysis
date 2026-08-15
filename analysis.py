import pandas as pd
import matplotlib.pyplot as plt

# Load the dataset
data = pd.read_csv("data/student_performance.csv")

# Display first five rows
print("First Five Students:")
print(data.head())

# Display dataset shape
print("\nDataset Shape:")
print(data.shape)

# Display column names
print("\nColumn Names:")
print(data.columns)

# Check for missing values
print("\nMissing Values:")
print(data.isnull().sum())

# Check data types
print("\nData Types:")
print(data.dtypes)

# Statistical summary
print("\nStatistical Summary:")
print(data.describe())

# Check duplicate records
print("\nDuplicate Rows:")
print(data.duplicated().sum())

# Calculate average marks for each student
data["Average_Marks"] = data[["Math", "Science", "English"]].mean(axis=1)

print("\nStudent Average Marks:")
print(data[["Student_ID", "Average_Marks"]])

# Calculate overall average marks
overall_average = data["Average_Marks"].mean()

print("\nOverall Average Marks:")
print(round(overall_average, 2))

# Find the highest-performing student
top_student = data.loc[data["Average_Marks"].idxmax()]

print("\nTop Performing Student:")
print(top_student)

# Find the lowest-performing student
lowest_student = data.loc[data["Average_Marks"].idxmin()]

print("\nLowest Performing Student:")
print(lowest_student)

# Calculate subject-wise average marks
subject_averages = data[["Math", "Science", "English"]].mean()

print("\nSubject-wise Average Marks:")
print(subject_averages.round(2))
# Subject-wise average marks
plt.figure(figsize=(8, 5))

plt.bar(
    subject_averages.index,
    subject_averages.values
)

plt.title("Average Marks by Subject")
plt.xlabel("Subject")
plt.ylabel("Average Marks")

plt.tight_layout()
plt.savefig("visualizations/subject_average_marks.png")

plt.show()
# Study hours vs average marks
plt.figure(figsize=(8, 5))

plt.scatter(
    data["Study_Hours"],
    data["Average_Marks"],
    s=80
)

plt.title("Study Hours vs Average Marks", fontsize=14)
plt.xlabel("Study Hours", fontsize=11)
plt.ylabel("Average Marks", fontsize=11)

plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig("visualizations/study_hours_vs_marks.png")

plt.show()
# Attendance vs average marks
plt.figure(figsize=(8, 5))

plt.scatter(
    data["Attendance"],
    data["Average_Marks"],
    s=80
)

plt.title("Attendance vs Average Marks", fontsize=14)
plt.xlabel("Attendance (%)", fontsize=11)
plt.ylabel("Average Marks", fontsize=11)

plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig("visualizations/attendance_vs_marks.png")

plt.show()
# Correlation between study hours and average marks
study_correlation = data["Study_Hours"].corr(data["Average_Marks"])

print("\nCorrelation: Study Hours vs Average Marks")
print(round(study_correlation, 2))
# Correlation between attendance and average marks
attendance_correlation = data["Attendance"].corr(data["Average_Marks"])

print("\nCorrelation: Attendance vs Average Marks")
print(round(attendance_correlation, 2))
# Create correlation matrix
correlation_matrix = data[
    ["Study_Hours", "Attendance", "Average_Marks"]
].corr()

print("\nCorrelation Matrix:")
print(correlation_matrix.round(2))
def interpret_correlation(value):
    if value >= 0.7:
        return "Strong positive relationship"
    elif value >= 0.3:
        return "Moderate positive relationship"
    elif value > -0.3:
        return "Weak or no linear relationship"
    elif value > -0.7:
        return "Moderate negative relationship"
    else:
        return "Strong negative relationship"


print("\nStudy Hours Interpretation:")
print(interpret_correlation(study_correlation))

print("\nAttendance Interpretation:")
print(interpret_correlation(attendance_correlation))
# Average study hours
average_study_hours = data["Study_Hours"].mean()

print("\nAverage Study Hours:")
print(round(average_study_hours, 2))
# Average attendance
average_attendance = data["Attendance"].mean()

print("\nAverage Attendance:")
print(round(average_attendance, 2))
# Students scoring above 80
high_performers = data[data["Average_Marks"] > 80]

print("\nNumber of Students Scoring Above 80:")
print(len(high_performers))# Students scoring below 70
low_performers = data[data["Average_Marks"] < 70]

print("\nNumber of Students Scoring Below 70:")
print(len(low_performers))
# Find the best-performing subject
best_subject = subject_averages.idxmax()
best_subject_average = subject_averages.max()

print("\nBest Performing Subject:")
print(best_subject)

print("Average Marks:")
print(round(best_subject_average, 2))
# Find the lowest-performing subject
lowest_subject = subject_averages.idxmin()
lowest_subject_average = subject_averages.min()

print("\nLowest Performing Subject:")
print(lowest_subject)

print("Average Marks:")
print(round(lowest_subject_average, 2))
print("\n" + "=" * 50)
print("FINAL DATA ANALYSIS SUMMARY")
print("=" * 50)

print(f"Number of Students: {len(data)}")
print(f"Average Study Hours: {average_study_hours:.2f}")
print(f"Average Attendance: {average_attendance:.2f}%")
print(f"Overall Average Marks: {overall_average:.2f}")
print(f"Best Subject: {best_subject}")
print(f"Lowest Subject: {lowest_subject}")
print(f"Students Scoring Above 80: {len(high_performers)}")
print(f"Students Scoring Below 70: {len(low_performers)}")
print(f"Study Hours Correlation: {study_correlation:.2f}")
print(f"Attendance Correlation: {attendance_correlation:.2f}")