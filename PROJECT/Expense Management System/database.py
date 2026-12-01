import mysql.connector
from datetime import date

def create_connection():
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password = "mysql@2026#dev!48",
        database="expense_manager"
    )

    return connection

def register_user(username, email, password):
    connection = create_connection()
    cursor = connection.cursor()

    query = """
        INSERT INTO users (username, email, password)
        VALUES (%s, %s, %s)
    """

    values = (username, email, password)

    cursor.execute(query, values)
    connection.commit()

    cursor.close()
    connection.close()

def login_user(username,password):
    connection = create_connection()
    cursor = connection.cursor()

    query = """
        SELECT user_id,username FROM users 
        WHERE username = %s AND password = %s
    """
    values = (username,password)
    cursor.execute(query,values)
    user = cursor.fetchone()
    cursor.close()
    connection.close()

    return user
# adding expense 
def add_expense(user_id, amount, category, description):
    connection = create_connection()
    cursor = connection.cursor()

    expense_date = date.today()

    query = """
        INSERT INTO expenses
        (user_id, amount, category, description, expense_date)
        VALUES (%s, %s, %s, %s, %s)
    """

    values = (user_id, amount, category, description, expense_date)

    cursor.execute(query, values)
    connection.commit()

    cursor.close()
    connection.close() 

def get_expenses(user_id):
    connection = create_connection()
    cursor = connection.cursor()

    query = """
        SELECT expense_id,amount,category,description, expense_date
        FROM expenses 
        WHERE user_id = %s
        ORDER BY expense_date DESC 
    """
    cursor.execute(query,(user_id,))
    expenses = cursor.fetchall()

    cursor.close()
    connection.close()

    return expenses

def delete_expense(expense_id,user_id):
    connection = create_connection()
    cursor = connection.cursor()

    query = """
        DELETE FROM expenses 
        WHERE expense_id = %s AND user_id = %s
    """
    values = (expense_id,user_id)
    cursor.execute(query,values)
    connection.commit()

    deleted = cursor.rowcount

    cursor.close()
    connection.close()

    return deleted 

def update_expense(expense_id,user_id,amount,category,description):
    connection = create_connection()
    cursor = connection.cursor()

    query = """
        UPDATE expenses 
        SET amount = %s,
            category = %s,
            description = %s
        WHERE expense_id = %s AND USER_ID = %S
    """
    values = (amount,category,description,expense_id,user_id)

    cursor.execute(query,values)
    connection.commit()

    updated = cursor.rowcount 
    cursor.close()
    connection.close()

    return updated 

def set_budget(user_id, amount, month, year):
    connection = create_connection()
    cursor = connection.cursor()

    query = """
        INSERT INTO budgets (user_id, amount, month, year)
        VALUES (%s, %s, %s, %s)
    """

    values = (user_id, amount, month, year)

    cursor.execute(query, values)
    connection.commit()

    cursor.close()
    connection.close()
def get_budget(user_id, month, year):
    connection = create_connection()
    cursor = connection.cursor()

    query = """
        SELECT amount
        FROM budgets
        WHERE user_id = %s AND month = %s AND year = %s
    """

    values = (user_id, month, year)

    cursor.execute(query, values)

    budget = cursor.fetchone()

    cursor.close()
    connection.close()

    if budget:
        return budget[0]

    return 0

def get_monthly_expense(user_id, month, year):
    connection = create_connection()
    cursor = connection.cursor()

    query = """
        SELECT COALESCE(SUM(amount), 0)
        FROM expenses
        WHERE user_id = %s
        AND MONTH(expense_date) = %s
        AND YEAR(expense_date) = %s
    """

    values = (user_id, month, year)

    cursor.execute(query, values)

    total = cursor.fetchone()[0]

    cursor.close()
    connection.close()

    return total
    
def get_expense_summary(user_id):
    connection = create_connection()
    cursor = connection.cursor()

    query = """
        SELECT
            COUNT(*),
            COALESCE(SUM(amount), 0),
            COALESCE(MAX(amount), 0),
            COALESCE(AVG(amount), 0)
        FROM expenses
        WHERE user_id = %s
    """

    cursor.execute(query, (user_id,))

    summary = cursor.fetchone()

    cursor.close()
    connection.close()

    return summary