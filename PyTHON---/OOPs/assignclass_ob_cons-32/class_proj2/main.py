from model2.employee import Employee
Employees = []
# 1. Take details of 5 students
for i in range(5):
    idy = int(input("Enter Your ID : "))
    name = input("Enter Name: ")
    salary = float(input("Enter salary : "))
    dep = input("Enter your department ")

    # 2. Create object
    employee = Employee(idy,name,salary,dep)

    # 3. Store object in list
    Employees.append(employee)

# 4. Display all employees.
print("-------details--------")
for empl in Employees:
    
    print(empl.employee_id,empl.name,empl.salary,empl.department)
print("----------------------")

# 5. Display employees whose salary is greater than 40,000.
print("----------greater salary----")
for empl in Employees:
    if empl.salary>=40000:
        print(empl.employee_id,empl.name,empl.salary,empl.department)

# 6. Display employees who belong to the IT department.
print("----------IT---------")
for empl in Employees:
    if empl.department =="IT" or empl.department =="it":
        print(empl.employee_id,empl.name,empl.salary,empl.department)
print("---------------------")

# 7. Find the employee having the highest salary.
maxim = 0
for empl in Employees:
    if empl.salary>maxim:
        maxim = empl.salary 
        employ = empl
print(employ.employee_id,employ.name,employ.salary,employ.department)
print()
# 8. Calculate total salary of all employees.
total = 0
for empl in Employees:
    total+=empl.salary
print("TOTAL SALARY OF ALL ---",total)
print()

# 9. Calculate average salary.
print("AVerage salary ---",total/len(Employees))
      
print()