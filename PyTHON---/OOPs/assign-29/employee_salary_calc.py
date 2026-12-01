# Assignment 2: Employee Salary Calculator

# A company wants to calculate an employee's gross salary.

# Create a class Employee with the following attributes:

# Employee ID
# Employee name
# Basic salary
# HRA percentage
# DA percentage

# Create the following methods:
# calculate_hra() – Calculate HRA.
# calculate_da() – Calculate DA.
# calculate_gross_salary() – Calculate gross salary.
# display_salary() – Display employee salary details.

# Formula:
# HRA = Basic Salary × HRA Percentage / 100
# DA = Basic Salary × DA Percentage / 100
# Gross Salary = Basic Salary + HRA + DA

class Employee:
    def __init__(self,em_id,name,salary,hra,da):
        self.em_id = em_id
        self.name = name 
        self.salary = salary
        self.hra = hra 
        self.da = da 

    def calculate_hra(self):
       HRA = self.salary *self.hra / 100
       return HRA 

    def calculate_da(self):
      DA = self.salary *self.da / 100
      return DA

    def calculate_gross_salary(self):
        Gross_Salary = self.salary + self.calculate_hra() + self.calculate_da()
        return Gross_Salary

    def display_salary(self):
        
        print("Employee ID       :",self.em_id)
        print("Employee name     :",self.name)
        print("Basic salary      :",self.salary)
        print("HRA Percentage    :", self.hra)
        print("HRA Amount        :", self.calculate_hra())
        print("DA Percentage     :", self.da)
        print("DA Amount         :", self.calculate_da())
        print("Gross Salary      :", self.calculate_gross_salary())

E1 = Employee(101,"Mahek",500000,20,5)
E1.calculate_hra()
E1.calculate_da()
E1.calculate_gross_salary()
E1.display_salary()
