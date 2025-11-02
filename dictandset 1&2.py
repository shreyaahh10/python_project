student = {"name": "Shreya","course": "Computer Science",
    "marks": 80
}
# Assign grade based on marks
if student["marks"] >= 90:
    student["grade"] = "A"
elif student["marks"] >= 75:
    student["grade"] = "B"
else:
    student["grade"] = "C"
print(student)