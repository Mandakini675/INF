
# Question 4: Student Result Processing System
# Scenario

# A college wants to automate result generation by calculating total marks, percentage, and grade.

# Requirements

# Create a class named Student with:

# roll_number
# student_name
# marks1
# marks2
# marks3

# Initialize the values using a constructor.

# Calculations
# Total = Marks1 + Marks2 + Marks3
# Percentage = Total / 3
# Grade Criteria
# Percentage Grade
# 90 and above A
# 75 to 89 B
# 60 to 74 C
# Below 60 D
# Sample Input
# Enter Roll Number : 101
# Enter Student Name : Priya Sharma
# Enter Marks in Subject 1 : 85
# Enter Marks in Subject 2 : 90
# Enter Marks in Subject 3 : 88
# Sample Output
# ------ Student Result ------
# Roll Number      : 101
# Student Name     : Priya Sharma
# Total Marks      : 263
# Percentage       : 87.67
# Grade            : B



class Student:
    def __init__(self, name, roll, english, maths, science):
        self.name = name
        self.roll = roll
        self.english = english
        self.maths = maths
        self.science = science

    def calculate_total(self):
        total = self.english + self.maths + self.science
        return total
    
    def calculate_percentage(self):
        total = self.english + self.maths + self.science
        return total/3
    def grade(self):
        if self.calculate_percentage()>=90:
          return "A"
        elif self.calculate_percentage()>=75:
            return "B"
        elif self.calculate_percentage()>=60:
            return "C"
        else:
            return "D"
      

    def display_result(self):
        print("------ Student Result ------")
        print("Student Name:",self.name)
        print("Roll Number :",self.roll)
        print("Total Marks :",self.calculate_total())
        print("Percentage  :",self.calculate_percentage(),"%")
        print("Grade       :",self.grade())

roll = int(input("Enter Roll Number : "))
name = input("Enter Student Name : ")
marks1 = float(input("Enter Marks in Subject 1 : "))
marks2 = float(input("Enter Marks in Subject 2 : "))
marks3 = float(input("Enter Marks in Subject 3 : "))

s1 = Student(name,roll,marks1,marks2,marks3)

s1.display_result()