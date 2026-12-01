import mysql.connector
from database.connection import Database

class CustomerDao:
    def add_customer(self,customer):
        conn = None
        cursor = None
        try:
            db = Database()
            conn = db.connect()
            cursor = conn.cursor()
            query = "insert into customer(name,phone,dob)values(%s,%s,%s)"
            values = (customer.name,customer.phone,customer.dob)
            
            cursor.execute(query,values)
            conn.commit()
            return True
        except mysql.connector.Error as e:
            if conn:
                conn.rollback()
                print("Database error :", e)
            return False

        finally:
            if cursor:
                    cursor.close()

            if conn and conn.is_connected():
                conn.close()
# ------------------------------>>>
    def get_customer_by_phone(self,phone):
        conn = None
        cursor = None

        try:

            db = Database()
            conn = db.connect()
            cursor = conn.cursor()
            query = "select * from customer where phone = %s"
        
            cursor.execute(query,(phone,))
            
            data = cursor.fetchone()
            return data

        except mysql.connector.Error as e:
            print("Database error :",e)
            return None
        finally:
            if cursor:
                cursor.close()
            if conn and conn.is_connected():
                conn.close()