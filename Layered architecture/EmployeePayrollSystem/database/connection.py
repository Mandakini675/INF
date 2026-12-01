import mysql.connector
class Database:
    def connect(self):
        conn = mysql.connector.connect(
            host = 'localhost',
            user = 'root',
            password = 'Mandakini@19',
            database = 'company_db'
        )
        return conn 
# db = Database()
# conn = db.connect()
# if conn.isconnection():
#     print("connected")