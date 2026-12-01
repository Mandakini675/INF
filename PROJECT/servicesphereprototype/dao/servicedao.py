from database.connection import Database
from model.service import Service
import mysql.connector

class ServiceDao:
    def get_all_services(self):
        conn = None
        cursor = None

        try:
            db = Database()
            conn = db.connect()
            cursor = conn.cursor()

            q = "SELECT * FROM service"
            cursor.execute(q)

            rows = cursor.fetchall()

            services = []
            for row in rows:
                serv = Service(row[1], row[2], row[3], row[4], row[0])
                services.append(serv)

            return services

        except mysql.connector.Error as e:
            print("Database error:", e)
            return None

        finally:
            if cursor:
                cursor.close()

            if conn and conn.is_connected():
                conn.close()