from model.employee import Employee
from service.employeeservice import EmployeeService

service = EmployeeService()

while True:

    print("\n======== EmployeePayrollSystem =======")
    print("1. Add Employee")
    print("2. Update name and salary")
    print("3. Display Employees")
    print("4. Department-wise Employee Report")
    # print("5. Salary Increment")
    print("6. Display Highest Paid Employee")
    print("7. Display Employees Above Average Salary")
    print("8. Exit")

    choice = input("Enter your choice :")

    if choice == "1":
        emp_id = int(input("Enter emp id :"))
        emp_name = input("Enter emp name :")
        department = input("Enter department :")
        salary = float(input("Enter salary :"))
        experience = int(input("Enter your experience :"))

        employee = Employee(emp_id,emp_name,department,salary,experience)
        service.addemployee(employee)
    elif choice == "2":
        emp_id = int(input("Enter emp id :"))
        emp_name = input("Enter new  emp name :")
        salary = float(input("Enter new salary :"))
        service.updateemployee(emp_id,emp_name,salary)
    
    elif choice == "3":
        result = service.getemployee()
        if result:
            print(" Employee ID |        Name  | Department |    Salary | Experience")
            for d in result:
                print(f" {d[0]} | {d[1]} | { d[2]} | {d[3]} | {d[4]}")
        else:
            print("No record found")

    elif choice == "4":
        dep = input("Enter Department Name:")
        result = service.dep_wise_employee(dep) 
        if result:
            print(f"Employees in {dep} Department")
            empcount = 0
            sumsalary = 0
            for d in result:
                print(f" {d[0]} | {d[1]} | { d[2]} | {d[3]} | {d[4]}")
                empcount +=1
                sumsalary += d[3]
            avg = sumsalary/empcount
            print(f"Total Employees: {empcount}")
            print(f"Average Salary: {avg}")
        else:
            print("No record found")

    elif choice == "6":
        row = service.highest_paid_emp()
        if row: 
            print(f"{row[0]} | {row[1]} | { row[2]} | {row[3]} | {row[4]}")
        else: 
            print("No record found")

    elif choice == "7":
        res = service.emp_above_average()
        if res:
            print(" Employee ID |        Name  | Department |    Salary | Experience")

            for d in res:
                print(f" {d[0]} | {d[1]} | { d[2]} | {d[3]} | {d[4]}")
           
    elif choice == "8":
        print("Thank you for using Employee Payroll Management System!")
        break

    else:
        print("INVALID CHOICE")