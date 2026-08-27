import csv
import os

name = input("Enter student full name: ")

subjects = ["Python", "Database", "Math", "English", "Computer"]
grade_points = []

for subject in subjects:
    mark = float(input(f"Enter marks for {subject}: "))

    if mark >= 90:
        grade = "A+"
        point = 10
    elif mark >= 80:
        grade = "A"
        point = 9
    elif mark >= 70:
        grade = "B"
        point = 8
    elif mark >= 60:
        grade = "C"
        point = 7
    elif mark >= 50:
        grade = "D"
        point = 6
    else:
        grade = "F"
        point = 0

    grade_points.append(point)

# Calculate CGPA
cgpa = sum(grade_points) / len(grade_points)

# Result
result = "Pass" if cgpa >= 4 else "Fail"

print(f"\nStudent Name : {name}")
print(f"CGPA         : {cgpa:.2f}")
print(f"Result       : {result}")

# Save to CSV
file_name = "student_results.csv"
file_exists = os.path.exists(file_name)

with open(file_name, "a", newline="") as file:
    writer = csv.writer(file)

    if not file_exists:
        writer.writerow([
            "Student Name",
            "CGPA",
            "Result"
        ])

    writer.writerow([
        name,
        round(cgpa, 2),
        result
    ])

print("\nResult has been saved to student_results.csv")
