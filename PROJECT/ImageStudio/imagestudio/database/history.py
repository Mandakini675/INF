import sqlite3


def create_history_table():

    connection = sqlite3.connect("history.db")

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            operation TEXT
        )
    """)

    connection.commit()
    connection.close()

def get_history():

    connection = sqlite3.connect("history.db")

    cursor = connection.cursor()

    cursor.execute(
        "SELECT operation FROM history ORDER BY id"
    )

    history = cursor.fetchall()

    connection.close()

    return history
    
def add_history(operation):

    connection = sqlite3.connect("history.db")

    cursor = connection.cursor()

    cursor.execute(
        "INSERT INTO history (operation) VALUES (?)",
        (operation,)
    )

    connection.commit()
    connection.close()