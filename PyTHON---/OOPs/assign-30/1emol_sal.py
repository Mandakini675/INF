# uestion 1: Employee Salary Management System
# Scenario

# A company wants to automate employee salary calculations. The HR department needs a system that calculates the gross salary of an employee by including allowances.

# Requirements

# Create a class named Employee with the following attributes:

# employee_id
# employee_name
# basic_salary

# Initialize the values using a constructor.

# Calculations
# HRA = 20% of Basic Salary
# DA = 15% of Basic Salary
# Gross Salary = Basic Salary + HRA + DA
# Sample Input
# Enter Employee ID : E101
# Enter Employee Name : Rahul Sharma
# Enter Basic Salary : 50000
# Sample Output
# ------ Employee Salary Details ------
# Employee ID      : E101
# Employee Name    : Rahul Sharma
# Basic Salary     : 50000.0
# HRA              : 10000.0
# DA               : 7500.0
# Gross Salary     : 67500.0

class Employee:
    hra = 20
    da = 10
    def __init__(self,idie,n,sal):
        self.employee_id = idie
        self.employee_name = n
        self.basic_salary = sal 

    def calculate_hra(self):
       HRA = self.basic_salary *self.hra/ 100
       return HRA 

    def calculate_da(self):
      DA = self.basic_salary * self.da / 100
      return DA

    def calculate_gross_salary(self):
        Gross_Salary = self.basic_salary + self.calculate_hra() + self.calculate_da()
        return Gross_Salary

    def display_salary(self):
        print("------ Employee Salary Details ------")
        print("Employee ID    :",self.employee_id)
        print("Employee name  :",self.employee_name)
        print("salary         :",self.basic_salary)
        print("HRA            :", self.calculate_hra())
        print("DA             :", self.calculate_da())
        print("Gross Salary      :", self.calculate_gross_salary())


idiee = input("Enter Employee ID :")
name = input("Enter Employee Name : ")
sal = int(input("Enter Basic Salary :"))

e1 = Employee(idiee,name,sal)
e1.display_salary()
