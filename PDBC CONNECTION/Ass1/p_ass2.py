import mysql.connector 

conn = mysql.connector.connect(
    host = 'localhost',
    port = 3306,
    user = 'root',
    password = "Mandakini@19",
    database = "Ass1"
)

cur = conn.cursor()

while True:
    
    print("\n===== EMPLOYEE MANAGEMENT SYSTEM =====")
    print("1. Add Employee")
    print("2. Display All Employees")
    print("3. Search Employee by Name")
    print("4. Update Employee Fees")
    print("5. Delete Employee")
    print("6. Exit")


    choice = int(input("\nEnter your choice: "))

    if choice == 1:
        eid = int(input("Enter Employee ID: "))
        ename = input("Enter Employee Name: ")
        department = input("Enter Department: ")
        salary = float(input("Enter Salary: "))
        city = input("Enter City: ")

        query = """Insert into employee_pdbc 
                values(%s,%s,%s,%s,%s)"""
        values = (eid,ename,department,salary,city)

        cur.execute(query,values)
        conn.commit()
        print("Employee added successfully")

    elif choice == 2:

        query = "select * from employee_pdbc"

        cur.execute(query)
        data = cur.fetchall()

        print("-------------------")
        for row in data:
            print(row)
        print("-------------------")

    elif choice == 3:
        search = input("Enter name to search:")
        query = "SELECT * FROM employee_pdbc where ename like %s"

        cur.execute(query,('%' + search + '%',))
        records = cur.fetchall()

        if records:
            for row in records:
                print(row)
        else:
            print("Employee Not Found")

    elif choice == 4:
        eid = int(input("Enter Employee ID:"))
        newsalary = float(input("Enter New Salary:"))

        query = "UPDATE employee_pdbc set salary = %s where eid = %s"
        values = (newsalary,eid)

        cur.execute(query,values)

        conn.commit()

        
    elif choice == 5:
        eid = int(input("Enter Employee ID to delete:"))

        query = "DELETE FROM employee_pdbc where eid = %s"
        cur.execute(query,(eid,))
        conn.commit()

        if cur.rowcount > 0:
            print("Employee deleted successfully.")
        else:
            print("Employee ID not found.")

    elif choice == 6:
        print("Exiting Employee Management System...")
        break

    else:
        print("Invalid choice. Please try again.")


cur.close()
conn.close()
