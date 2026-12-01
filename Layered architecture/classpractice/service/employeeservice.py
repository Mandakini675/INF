from Dao.employeedao import Employeedao
class EmployeeService:
    def addemployee(self,employee):
        if employee.id<=0:
            print("id must be positive")
        if employee.name.strip() == "":
            print("Name can not be empty")
            return 
        print("Service : Processing Employee")

        dao = Employeedao()
        dao.saveemployee(employee)

    def display_all_employees(self):
        dao = Employeedao()
        employee = dao.getAllEmployee()
        if len(employee)==0:
            print("No employee for ")
            return 
        for emp in employee:
            print("===============DISPLAYED==================")
            print("ID:",emp.id)
            print("Name :",emp.name)
            print("Salary :",emp.salary)
        print("=================================")
            
    def search_employee(self,eid):
        dao = Employeedao()
        employee = dao.getemployeebyid(eid)
        if employee is None:
            print("Employee not found")
        else:
            print("==========SEARCHED============")
            print("ID:",employee.id)
            print("Name :",employee.name)
            print("Salary :",employee.salary)
            print("======================")
    
    def modify_employee(self,employee):
        dao = Employeedao()
        if employee.name.strip() == "":
            print("employee can not be empty")
            return 
        affectedrows = dao.update_employee(employee)
        if affectedrows>0:
            print("~"*30)
            print("Employee updated succcessfully")
            print("~"*30)
        else:
            print("Employee not found")
    
    def delete_employee(self,eid):
        dao = Employeedao() 
        isdeleted = dao.delete_employee(eid)
        if isdeleted>0:
            print("~"*30)
            print("Employee Deleted Successfully")
        else:
            print("Employee not found")