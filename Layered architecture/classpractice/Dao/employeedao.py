from database.connection import database
from model.employee import Employee
class Employeedao:
    def saveemployee(self,employee):
        print("DAO :saving employee")
        db = database()
        connection = db.connect()
        cursor = connection.cursor()
        query = """insert into employee_arch(id,name,salary)
            values(%s,%s,%s)"""
        values = (employee.id,employee.name,employee.salary)
        cursor.execute(query,values)
        connection.commit()
        cursor.close()
        connection.close()
        print("Employee saved successfully")

    def getAllEmployee(self):
        db = database()
        connection = db.connect()
        cursor = connection.cursor()
        query = """select id,name,salary from employee_arch"""
        cursor.execute(query)
        rows = cursor.fetchall()
        employees = []
        for row in rows:
            employee = Employee(row[0],row[1],row[2])
            employees.append(employee)
        cursor.close()
        connection.close()
        return employees
    
    def getemployeebyid(self,id):
        db = database()
        connection = db.connect()
        cursor = connection.cursor()
        query = """select * from employee_arch where id = %s"""
        cursor.execute(query,(id,))
        row = cursor.fetchone()
        cursor.close()
        connection.close()
        if row is not None:
            employee = Employee(row[0],row[1],row[2])
            return employee
        return None
        
    def update_employee(self,employee):
        db = database()
        connection = db.connect()
        cursor = connection.cursor()
        query = "update employee_arch set name  = %s,salary = %s where id = %s"
        values = (employee.name,employee.salary,employee.id)
        cursor.execute(query,values)
        connection.commit()
        affectedrows = cursor.rowcount
        cursor.close()
        connection.close()
        return affectedrows

    def delete_employee(self,id):
        db = database()
        connection = db.connect()
        cursor = connection.cursor()
        query = "delete from employee_arch where id = %s"
        cursor.execute(query,(id,))
        connection.commit()
        affectedrows = cursor.rowcount
        cursor.close()
        connection.close()
        return affectedrows