from database.connection import Database
import mysql.connector
class ProviderServiceDao:
    def add_provider_service(self, provider_id, service_id):
        conn = None 
        cursor = None
        try:
            db = Database()
            conn = db.connect()
            cursor = conn.cursor()

            q = "INSERT INTO provider_service (provider_id, service_id) VALUES (%s, %s)"
            v = (provider_id,service_id)
            cursor.execute(q,v)

            conn.commit()
            return True

        except mysql.connector.Error as e:
            if conn:
                conn.rollback()
            print("Database failed :",e)
            return False

        finally:
            if cursor:
                cursor.close()
            if conn and conn.is_connected():
                conn.close()
    
    def get_services_by_provider(self,provider_id):
        conn = None 
        cursor = None
        try:
            db = Database()
            conn = db.connect()
            cursor = conn.cursor()

            q = "select s.* from service s join provider_service ps on s.service_id = ps.service_id where provider_id = %s"
            cursor.execute(q,(provider_id,))

            Offeredserv = cursor.fetchall()

            services = []
            for serv in Offeredserv:
                services.append([serv[0],serv[1]])
            return services

        except mysql.connector.Error as e:
            if conn:
                conn.rollback()
            return f"Database failed : {e}"
            
        finally:
            if cursor:
                cursor.close()
            if conn and conn.is_connected():
                conn.close()
    
    def get_providers_by_service(self, service_id):
        conn = None 
        cursor = None
        try:
            db = Database()
            conn = db.connect()
            cursor = conn.cursor()

            q = """select p.provider_id ,p.name 
                from provider p 
                join provider_service ps
                on p.provider_id = ps.provider_id
                where ps.service_id = %s"""

            cursor.execute(q,(service_id,))
            provideroffering = cursor.fetchall()

            return provideroffering

        except mysql.connector.Error as e:
            if conn:
                conn.rollback()
            return f"Database failed : {e}"
            
        finally:
            if cursor:
                cursor.close()
            if conn and conn.is_connected():
                conn.close()