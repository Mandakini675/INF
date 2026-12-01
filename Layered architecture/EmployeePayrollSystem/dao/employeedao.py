from database.connection import Database
from model.employee import Employee
import mysql.connector
class EmployeeDao:
    def addemployee(self,employee):
        conn = None
        cur = None
        try :
            
            db = Database()
            conn = db.connect()
            cur = conn.cursor()

            query = "insert into employee VALUES(%s,%s,%s,%s,%s)"
            VALUES = (employee.emp_id,employee.emp_name,employee.department,employee.salary,employee.experience)

            cur.execute(query,VALUES)
            conn.commit()
            cur.close()
            conn.close()
            return True
        except mysql.connector.Error as e:
            if conn:
                conn.rollback()
                print("Database Error :", e)
                return False
        finally:
            if cur:
                cur.close()
            if conn:
                conn.close()
            

    def updateemployee(self,emp_id,emp_name,salary):
        conn = None
        cur = None
        try :
            
            db = Database()
            conn = db.connect()
            cur = conn.cursor()

            query = "update employee set emp_name = %s,salary = %s where emp_id = %s"
            VALUES = (emp_name,salary,emp_id)
            cur.execute(query,VALUES)
            conn.commit()   
            return True
        except mysql.connector.Error as e:
            if conn:
                conn.rollback()
                return False
        finally:
            if cur:
                cur.close()
            if conn:
                conn.close()
    
    def getemployee(self):
        conn = None
        cur = None
        try :
            
            db = Database()
            conn = db.connect()
            cur = conn.cursor()

            query = "select * from employee"
            cur.execute(query)
            data = cur.fetchall() 
            return data
        except mysql.connector.Error as e:
            if conn:
                conn.rollback()
                return None
        finally:
            if cur:
                cur.close()
            if conn:
                conn.close()
    def dep_wise_employee(self,dep):
        conn = None
        cur = None
        try :
            
            db = Database()
            conn = db.connect()
            cur = conn.cursor()

            query = "select * from employee where department = %s"
            cur.execute(query,(dep,))
            data = cur.fetchall() 
            return data
        except mysql.connector.Error as e:
            if conn:
                conn.rollback()
                return None
        finally:
            if cur:
                cur.close()
            if conn:
                conn.close()
    def highest_paid_emp(self):
        conn = None
        cur = None
        try :
            
            db = Database()
            conn = db.connect()
            cur = conn.cursor()

            query = "select * from employee order by salary desc limit 1"
            cur.execute(query)
            data = cur.fetchone() 
            return data
        except mysql.connector.Error as e:
            if conn:
                conn.rollback()
                return None
        finally:
            if cur:
                cur.close()
            if conn:
                conn.close()
    def emp_above_average(self):
        conn = None
        cur = None
        try :
            
            db = Database()
            conn = db.connect()
            cur = conn.cursor()

            query = "select * from employee where salary >(select avg(salary) from employee)"
            cur.execute(query)
            data = cur.fetchall() 
            return data
        except mysql.connector.Error as e:
            if conn:
                conn.rollback()
                return None
        finally:
            if cur:
                cur.close()
            if conn:
                conn.close()