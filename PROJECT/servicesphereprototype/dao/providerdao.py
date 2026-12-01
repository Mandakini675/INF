import mysql.connector
from database.connection import Database

class ProviderDao:
    def add_provider(self,provider):
        conn = None 
        cursor = None
        try:
            db = Database()
            conn = db.connect()
            cursor = conn.cursor()
            q = "insert into provider (name, phone, active) values(%s,%s,%s)"
            v =(provider.name,provider.phone,provider.active)
            cursor.execute(q,v)
            conn.commit()
            
            return True
        except mysql.connector.Error as e:
            if conn:
                conn.rollback()
            print("Database Failed :",e)
            return False
        finally:
            if cursor:
                cursor.close()
            if conn and conn.is_connected():
                conn.close()
    # --------------------------------------------
    def get_provider_by_phone(self,phone):
        conn = None
        cursor = None
        try:
            db = Database()
            conn = db.connect()
            cursor = conn.cursor()
            query = "select * from provider where phone = %s"
        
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