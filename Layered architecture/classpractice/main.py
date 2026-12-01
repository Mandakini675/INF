from service.employeeservice import EmployeeService
from model.employee import Employee
print("Welcome to our software")
# we stored class into service variable 
service=EmployeeService()

while True:
    print("1.Add Employee")
    print("2.Display Employees ")
    print("3.Search Employee by ID")
    print("4.UPdate name and salary using id")
    print("5.Delete employee")
    print("6 Exit")
    choice=int(input("Enter your choice: "))
    match choice:
        case 1:
            eid=int(input("Enter ID: "))
            name=input("Enter Name: ")
            salary=float(input("Enter Salary: "))

            employee=Employee(eid,name,salary)
            
            service.addemployee(employee)
        case 2:
            service.display_all_employees()
        case 3:
            id=int(input("Enter Employee ID to search: "))
            service.search_employee(id)
        case 4:
            eid=int(input("Enter ID: "))
            name=input("Enter new Name : ")
            salary=float(input("Enter new Salary : "))
            employee=Employee(eid,name,salary)
            # 😭 i got confused how we are accessing service folder
            service.modify_employee(employee)
        case 5:
            eid=int(input("Enter ID: "))
            service.delete_employee(eid)
        case 6:
            print("application closed")
        case __:
            print("invalid choice")