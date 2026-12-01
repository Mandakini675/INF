

class Employee:

    def __init__(self,idyy,name,salary):
        self.employee_id = idyy
        self.employee_name = name 
        self.salary = salary
    @property
    def salary(self):
        return self._salary

    @salary.setter
    def salary(self, value):
        if value >= 0:
            self._salary = value
        else:
            print("Salary cannot be negative")

    @salary.deleter
    def salary(self):
        del self._salary 

    def display_details(self):
        print(f"Employee ID: {self.employee_id}")
        print(f"Employee Name: {self.employee_name}")
        print(f"Salary: {self.salary}")

class Developer(Employee):

    def __init__(self, idyy, name, salary, lang):
        super().__init__(idyy, name, salary)
        self.programming_language = lang

    def display_details(self):
        super().display_details()
        print(f"Role: Developer")
        print(f"Programming Language: {self.programming_language}")

    def write_code(self):
        print(
            f"{self.employee_name} is developing applications "
            f"using {self.programming_language}."
        )
class Manager(Employee):

    def __init__(self, idyy, name, salary, team):
        super().__init__(idyy, name, salary)
        self.team_size = team

    def display_details(self):
        super().display_details()
        print("Role: Manager")
        print(f"Team Size: {self.team_size}")

    def manage_team(self):
        print(
            f"{self.employee_name} is managing a team "
            f"of {self.team_size} members."
        )
print("============================================================")
print("                 EMPLOYEE MANAGEMENT SYSTEM")
print("============================================================")


employee_id = int(input("Enter Employee ID: "))
employee_name = input("Enter Employee Name: ")
salary = float(input("Enter Salary: "))

print("\n1. Developer")
print("2. Manager")

employee_type = int(input("Enter Employee Type: "))


if employee_type == 1:

    programming_language = input("Enter Programming Language: ")

    employee = Developer(
        employee_id,
        employee_name,
        salary,
        programming_language
    )

elif employee_type == 2:

    team_size = int(input("Enter Team Size: "))

    employee = Manager(
        employee_id,
        employee_name,
        salary,
        team_size
    )

else:
    print("Invalid Employee Type")
    exit()


print("\n## Employee Details")

employee.display_details()

print()

if employee_type == 1:
    employee.write_code()

elif employee_type == 2:
    employee.manage_team()