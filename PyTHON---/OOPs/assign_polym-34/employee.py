# Assignment 1 – Employee Bonus System

# Create a parent class Employee with the following attributes:

# employee_id
# employee_name
# salary

# Create two child classes:

# Developer
# Manager


# Requirements

# Take employee details from the user.
# Use super() to initialize the common attributes.
# Create a method calculate_bonus() in the parent class.
# Override calculate_bonus() in both child classes.
# Developer gets 10% of salary as bonus.
# Manager gets 20% of salary as bonus.
# Display employee details, bonus and total salary.
# Sample Input
# Enter Employee ID: 101
# Enter Employee Name: Rahul
# Enter Salary: 50000
# Enter Employee Type: Developer

# Expected Output
# ----- Employee Details -----
# Employee ID   : 101
# Employee Name : Rahul
# Salary        : 50000
# Employee Type : Developer
# Bonus         : 5000
# Total Amount  : 55000


class Employee:

    def __init__(self,idyy,name,salary):
        self.employee_id = idyy
        self.employee_name = name 
        self.salary = salary
     

    def display_details(self):
        print("----- Employee Details -----")
        print(f"Employee ID: {self.employee_id}")
        print(f"Employee Name: {self.employee_name}")
        print(f"Salary: {self.salary}")

class Developer(Employee):

    def __init__(self, idyy, name, salary):
        super().__init__(idyy, name, salary)
        
    
    def calculate_bonus(self):
       self.bonus = self.salary*0.1
       return self.bonus

    def display_details(self):
        super().display_details()
        print(f"Employee Type : Developer")
        print(f"Bonus         : {self.calculate_bonus()}")
        print(f"Total Amount  : {self.bonus + self.salary}")
        

    
class Manager(Employee):

    def __init__(self, idyy, name, salary):
        super().__init__(idyy, name, salary)
        
    def calculate_bonus(self):
        self.bonus = self.salary*0.2
        return self.bonus
    
    def display_details(self):
        super().display_details()
        print(f"Employee Type : Manager")
        print(f"Bonus         : {self.calculate_bonus()}")
        print(f"Total Amount  : {self.bonus+ self.salary}")
        
# -----------------------details from user  

idy = input("enter the employee id :")
name = input("Enter Employee name  :")
salary = int(input("Enter your salary "))

print("1.Developer")
print("2.Manager")

ch = int(input("Enter your job type :"))
if ch == 1:
    emp1 = Developer(idy,name,salary)
    emp1.display_details()

elif ch ==2:
    emp2 = Manager(idy,name,salary)
    emp2.display_details()
