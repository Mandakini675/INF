from database.connection import database 
from model.student import Student 

class StudentDao :

    def  add_student(self,stud):
        db = database()
        conn = db.connect()
        cur = conn.cursor()
        query = """INSERT INTO student_arch (rollno, name, age, marks)
            VALUES(%s,%s,%s,%s)"""
        values = (stud.rollno,stud.name,stud.age,stud.marks)        
        try:
            cur.execute(query, values)
            conn.commit()
            return True

        except mysql.connector.Error as e:
            print("Database error:", e)
            return False

        finally:
            cur.close()
            conn.close()


    def getAllStudent(self):
        db = database()
        conn = db.connect()
        cur = conn.cursor()
        query = "select * from student_arch"
        cur.execute(query)
        students = []
        rows = cur.fetchall()
        
        for row in rows:
            st = Student(row[0],row[1],row[2],row[3])
            students.append(st)
        cur.close()
        conn.close()
        return students

    def getbyname(self,name):
        db = database()
        conn = db.connect()
        cur = conn.cursor()
        query = "select * from student_arch where name = %s"
        try:
            cur.execute(query,(name,))
            students = []
            rows = cur.fetchall()
            
            for row in rows:
                st = Student(row[0],row[1],row[2],row[3])
                students.append(st)
            return students

        except mysql.connector.Error as e:
            print("Database error:", e)
            return []
            
        finally:
            cur.close()
            conn.close()

    def deletebyname(self,name):
        db = database()
        conn = db.connect()
        cur = conn.cursor()
        query = "delete from student_arch where name = %s"
        cur.execute(query,(name,))
        conn.commit()
        affectedrows = cur.rowcount
        cur.close()
        conn.close()
        return affectedrows
    
    
    def update_marks(self,stud):
        db = database()
        conn = db.connect()
        cur = conn.cursor()
        query = "update student_arch set marks = %s where name = %s"
        values = (stud.marks,stud.name)
        cur.execute(query,values)
        connection.commit()
        affectedrows = cur.rowcount
        cur.close()
        connection.close()
        return affectedrows
    