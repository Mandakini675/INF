import mysql.connector
from database.connection import Database

class BookingDao:
    def add_booking(self,booking):
        conn = None
        cursor = None
        try:
            db = Database()
            conn = db.connect()
            cursor = conn.cursor()
            q = """insert into booking (
                cust_id, 
                provider_id, 
                service_id,
                booking_date,
                start_time,
                end_time,
                amount) 
                values(%s,%s,%s,%s,%s,%s,%s)"""
            values = (
                booking.cust_id,
                booking.provider_id,
                booking.service_id,
                booking.booking_date,
                booking.start_time,
                booking.end_time,
                booking.amount
            )
            cursor.execute(q,values)
            conn.commit()

            return True
        except mysql.connector.Error as e:
            if conn:
                conn.rollback()
            return False

        finally:
            if cursor:
                cursor.close()
            if conn and conn.is_connected():
                conn.close()
            
    def get_all_bookings(self):

        conn = None
        cursor = None
        try:
            db = Database()
            conn = db.connect()
            cursor = conn.cursor()
            q = """ select b.booking_id,
            c.name,
            p.name,
            s.service_name,
            b.booking_date,
            b.start_time,b.end_time,
            b.amount,b.status from booking b
            join customer c on c.cust_id = b.cust_id
            join provider p on p.provider_id = b.provider_id
            join service s ON s.service_id = b.service_id """

            cursor.execute(q)
            rows = cursor.fetchall()

            bookings = []
            for row in rows:
                bookings.append(row)
            return bookings

        except mysql.connector.Error as e:
            if conn:
                conn.rollback()
            print("Database error:", e)
            return []

        finally:
            if cursor:
                cursor.close()
            if conn and conn.is_connected():
                conn.close()
    
    def check_provider_availability(self,booking):
        conn = None
        cursor = None
        try:
            db = Database()
            conn = db.connect()
            cursor = conn.cursor()
            query = """SELECT booking_id
                FROM booking
                WHERE provider_id = %s
                AND booking_date = %s
                AND start_time < %s
                AND end_time > %s
                AND status NOT IN ('Cancelled', 'Rejected')"""
            val = (booking.provider_id,booking.booking_date,booking.end_time,booking.start_time)
            cursor.execute(query,val)
            res = cursor.fetchall()
            
            return res
            
        except mysql.connector.Error as e:
            if conn:
                conn.rollback()
            print("Database error:", e)
            return []

        finally:
            if cursor:
                cursor.close()
            if conn and conn.is_connected():
                conn.close()
    
    def get_customer_bookings(self, cust_id):
        conn = None
        cursor = None
        try:
            db = Database()
            conn = db.connect()
            cursor = conn.cursor()
            query = """select 
                b.booking_id,
                s.service_name,
                p.name,
                b.booking_date,
                b.start_time,
                b.end_time,
                b.status
            from booking b
            join service s
                on b.service_id = s.service_id
            join provider p
                on b.provider_id = p.provider_id
            where b.cust_id = %s"""

            cursor.execute(query,(cust_id,))
            res = cursor.fetchall()

            return res        
        except mysql.connector.Error as e:
            if conn:
                conn.rollback()
            print("Database error:", e)
            return []

        finally:
            if cursor:
                cursor.close()
            if conn and conn.is_connected():
                conn.close()
    
    def get_provider_bookings(self, provider_id):
        conn = None
        cursor = None
        try:
            db = Database()
            conn = db.connect()
            cursor = conn.cursor()
            query = """select 
                b.booking_id,
                s.service_name,
                c.name,
                b.booking_date,
                b.start_time,
                b.end_time,
                b.status
            from booking b
            join service s
                on b.service_id = s.service_id
            join customer c
                ON b.cust_id = c.cust_id
            where b.provider_id = %s"""

            cursor.execute(query,(provider_id,))
            res = cursor.fetchall()

            return res        
        except mysql.connector.Error as e:
            if conn:
                conn.rollback()
            print("Database error:", e)
            return []

        finally:
            if cursor:
                cursor.close()
            if conn and conn.is_connected():
                conn.close()
    
    def get_pending_provider_bookings(self, provider_id):
        conn = None
        cursor = None
        try:
            db = Database()
            conn = db.connect()
            cursor = conn.cursor()
            query = """SELECT
            b.booking_id,
            s.service_name,
            c.name,
            b.booking_date,
            b.start_time,
            b.end_time,
            b.status
        FROM booking b
        JOIN service s
            ON b.service_id = s.service_id
        JOIN customer c
            ON b.cust_id = c.cust_id
        WHERE b.provider_id = %s
        AND b.status = 'Pending'"""

            cursor.execute(query,(provider_id,))
            res = cursor.fetchall()

            return res        
        except mysql.connector.Error as e:
            if conn:
                conn.rollback()
            print("Database error:", e)
            return []

        finally:
            if cursor:
                cursor.close()
            if conn and conn.is_connected():
                conn.close()

    def update_booking_status(self, booking_id, status):
            conn = None
            cursor = None
            try:
                db = Database()
                conn = db.connect()
                cursor = conn.cursor()
                query = "update booking set status = %s where booking_id = %s"

                cursor.execute(query,(status,booking_id))
                conn.commit()
                return True  

            except mysql.connector.Error as e:
                if conn:
                    conn.rollback()
                print("Database error:", e)
                return False

            finally:
                if cursor:
                    cursor.close()
                if conn and conn.is_connected():
                    conn.close()