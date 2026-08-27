import csv
import os

name=input("enter student full name:")
subjects=["python","database","Math","english","computer"]
marks=[]

for subject in subjects:
    mark=float(input(f"enter marks for {subject}:"))
    marks.append(mark)

total=sum(marks)
average=total/len(marks)


if average>=90:
    grade="A+"
elif average>=80:
    grade="A"
elif average>=70:
    grade="B"
elif average>=60:
    grade="B+"
elif average>=50:
    grade="D"
else:
    grade="F"


result="pass" if average >=40 else "fail"

print(f"student name : {name}")
print(f"total marks  :{total}")
print(f"average      : {average:2f}")
print(f"grade        :{grade}")
print(f"result       : {result}")

file_name="student_results.csv"
file_exists=os.path.exists(file_name)

with open(file_name, "a",newline="") as file:
    writer=csv.writer(file)

    if not file_exists:
        writer.writerow(
            "student Name",
            "total Marks",
            "average",
            "grade",
            "result"
        )

    writer.writerow([
        name,
        total,
        round(average,2),
        grade,
        result
    ])

print("\n result has been saved to student_results.csv")