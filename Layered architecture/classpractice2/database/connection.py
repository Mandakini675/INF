import mysql.connector

class database:
    def connect(self):
        connection = mysql.connector.connect(
            host = 'localhost',
            user = 'root',
            port = 3306,
            password = 'Mandakini@19',
            database = 'student_layered'
        )

        return connection
    
