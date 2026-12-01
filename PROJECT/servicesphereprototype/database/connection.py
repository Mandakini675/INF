import mysql.connector
class Database:
    def connect(self):
        connection = mysql.connector.connect(
            host = 'localhost',
            user = 'root',
            port = 3306,
            password = 'Mandakini@19',
            database = "servicesphereprototype"
        )
        return connection 
    
# db = Database()
# connection = None


# connection = db.connect()
# print("Database connected successfully!")