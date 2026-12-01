from dao.employeedao import EmployeeDao

class EmployeeService:

    def addemployee(self,employee):
        if employee.salary<0: 
            return "Salary can not be negative"
        if employee.experience<0:
            return "EXPerience can not be negative"
        dao = EmployeeDao()
        res = dao.addemployee(employee)
        if res:
            print("Employee added successfully!")
        else:
            print("Employee ID already exists!")
    
    def updateemployee(self,emp_id,emp_name,salary):
        if salary<0: 
            return "Salary can not be negative"
        dao = EmployeeDao()
        res = dao.updateemployee(emp_id,emp_name,salary)
        if res:
            print("Employee details updated successfully!")
        else:
            print("Employee not found!")
    
    def getemployee(self):
        dao = EmployeeDao()
        data = dao.getemployee()
        return data 
    
    def dep_wise_employee(self,dep):
        dao = EmployeeDao()
        data = dao.dep_wise_employee(dep)
        return data 
    
    def highest_paid_emp(self):
        dao = EmployeeDao()
        data = dao.highest_paid_emp()
        return data

    def emp_above_average(self):
        dao = EmployeeDao()
        data = dao.emp_above_average()
        return data