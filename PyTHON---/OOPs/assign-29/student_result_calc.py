# Assignment 1: Student Result Calculator

#  A school wants to calculate the total marks and percentage of a student.

# Create a class Student with the following attributes:

# Student name

# Roll number

# Marks in English

# Marks in Mathematics

# Marks in Science

# Create the following methods:

# calculate_total() – Calculate the total marks.

# calculate_percentage() – Calculate the percentage.

# display_result() – Display student details, total, and percentage.

# Expected output:

# Student Name: Ajay
# Roll Number: 101
# Total Marks: 240
# Percentage: 80.0%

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
        return total//3

    def display_result(self):
        print("Student Name:",self.name)
        print("Roll Number :",self.roll)
        print("Total Marks :",self.calculate_total())
        print("Percentage  :",self.calculate_percentage(),"%")

s1 = Student("mahek",565458400,56,89,92)
s1.calculate_total()
s1.calculate_percentage()
s1.display_result()