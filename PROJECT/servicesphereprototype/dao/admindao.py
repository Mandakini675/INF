import mysql.connector
from database.connection import Database

class AdminDao:
    
    def get_platform_counts(self):
        conn = None
        cursor = None
        try:
            db = Database()
            conn = db.connect()
            cursor = conn.cursor()

            q = """
                SELECT
                    (SELECT COUNT(*) FROM customer),
                    (SELECT COUNT(*) FROM provider),
                    (SELECT COUNT(*) FROM service),
                    (SELECT COUNT(*) FROM booking)
            """

            cursor.execute(q)
            result = cursor.fetchone()

            return result

        except Exception as e:
            print("Database error:", e)
            return None

        finally:
            if cursor:
                cursor.close()
            if conn:
                conn.close()
    
    def get_booking_status_counts(self):
        conn = None
        cursor = None

        try:
            db = Database()
            conn = db.connect()
            cursor = conn.cursor()

            q = """
                SELECT status, COUNT(*)
                FROM booking
                GROUP BY status
            """

            cursor.execute(q)
            result = cursor.fetchall()

            return result

        except Exception as e:
            print("Database error:", e)
            return None

        finally:
            if cursor:
                cursor.close()
            if conn:
                conn.close()