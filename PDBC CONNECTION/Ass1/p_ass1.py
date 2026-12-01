import mysql.connector

conn = mysql.connector.connect(
    host = 'localhost',
    port = 3306,
    user = "root",
    password = 'Mandakini@19',
    database = "Ass1"
)

cur = conn.cursor()


while True:

    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. Display All Students")
    print("3. Search Student by Name")
    print("4. Update Student Fees")
    print("5. Delete Student")
    print("6. Exit")


    choice = int(input("\nEnter your choice: "))


    # 3. Add Student
    if choice == 1:

        sid = int(input("Enter Student ID: "))
        sname = input("Enter Student Name: ")
        course = input("Enter Course: ")
        fees = float(input("Enter Fees: "))
        city = input("Enter City: ")

        query = """
        INSERT INTO student_pdbc
        (sid, sname, course, fees, city)
        VALUES (%s, %s, %s, %s, %s)
        """

        values = (sid, sname, course, fees, city)

        cur.execute(query, values)
        conn.commit()

        print("Student added successfully.")

    elif choice == 2:

        query = "select * from student_pdbc"
        cur.execute(query)

        records = cur.fetchall()
        print("---------------------------------------------")

        for row in records:
            print(row)
            
    elif choice == 3:
        
        name = input("Enter Student Name To Search:")

        query = "select * from student_pdbc where sname like %s"

        cur.execute(query,('%' + name + '%',))
        records = cur.fetchall()

        if records:
            for row in records:
                print(row)
        else:
            print("Student Not Found")

    elif choice == 4:
        id = int(input("Enter student ID:"))
        fees = float(input("Enter New Fees:"))

        query = "update student_pdbc set fees = %s where sid = %s"
        cur.execute(query,(fees,id))
        conn.commit()

    elif choice == 5:

        sid = int(input("Enter Student ID to delete: "))

        query = "DELETE FROM student_pdbc WHERE sid = %s"

        cur.execute(query, (sid,))
        conn.commit()

        if cur.rowcount > 0:
            print("Student deleted successfully.")
        else:
            print("Student ID not found.")

    elif choice == 6:

        print("Exiting Student Management System...")
        break


    else:
        print("Invalid choice. Please try again.")


# 9. Close Connection
cur.close()
conn.close()
