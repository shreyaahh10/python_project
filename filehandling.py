# Write to file
with open("ai_students.txt", "w") as f:
    f.write("NAME MARKS GRADE\n")
    f.write("SNEHA 95 A\nAKHILA 90 B\nSUKANYA 74 D\nARCHANA 88 C\nANJU 72 D\n")

# Read and display students scoring above 75
with open("ai_students.txt", "r") as f:
    f.readline()  # skip header
    for line in f:
        name, marks, grade = line.split()
        if int(marks) > 75:
            print(name, marks)