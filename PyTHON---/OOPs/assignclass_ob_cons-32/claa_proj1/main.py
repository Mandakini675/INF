
from models.class_module import Student

students = []

# 1. Take details of 5 students
for i in range(5):
    roll = int(input("Enter Roll No: "))
    name = input("Enter Name: ")
    marks = float(input("Enter Marks: "))

    # 2. Create object
    student = Student(roll, name, marks)

    # 3. Store object in list
    students.append(student)


# 4. Display all students
print("\nAll Students:")
for student in students:
    print(student.roll_no, student.name, student.marks)


# 5. Students having marks greater than 60
print("\nStudents having marks greater than 60:")
for student in students:
    if student.marks > 60:
        print(student.roll_no, student.name, student.marks)


# 6. Student having highest marks
highest = students[0]

for student in students:
    if student.marks > highest.marks:
        highest = student

print("\nHighest Marks:")
print(highest.roll_no, highest.name, highest.marks)


# 7. Average marks
total = 0

for student in students:
    total += student.marks

average = total / len(students)

print("\nAverage Marks:")
print(average)