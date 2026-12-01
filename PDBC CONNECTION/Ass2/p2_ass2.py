import mysql.connector

conn = mysql.connector.connect(
    host = 'localhost',
    port = 3306,
    user = 'root',
    password = 'Mandakini@19',
    database = 'Ass2'
)
cur = conn.cursor()

while True:

    print("\n===== COMPANY EMPLOYEE MANAGEMENT SYSTEM =====")
    print("1. Add Department")
    print("2. Add Employee")
    print("3. Display All Employees with Department")
    print("4. Search Employee by Name")
    print("5. Update Employee Salary")
    print("6. Update Employee Department")
    print("7. Delete Employee")
    print("8. Display Department-wise Employee Count")
    print("9. Display Department-wise Average Salary")
    print("10. Display Employees Earning More Than Average Salary")
    print("11. Display Employees Earning More Than Their Department Average")
    print("12. Display Employees Working in the IT Department")
    print("13. Display Departments Having More Than One Employee")
    print("14. Display Employee and Manager Names using Self Join")
    print("15. Display Departments with No Employees")
    print("16. Exit")

    choice = int(input("\nEnter your choice: "))

    if choice == 1:
                
        department_id = int(input("Enter Department ID: "))
        department_name = input("Enter Department Name: ")
        location = input("Enter Location: ")

        query = """INSERT INTO department_pdbc
            (dept_id, dept_name, location)
            VALUES(%s,%s,%s)"""
        values = (department_id,department_name,location)
        cur.execute(query,values)
        conn.commit()

        if cur.rowcount >0:
            print("Department inserted successfully.")

    elif choice == 2:
        emp_id = int(input("Enter Employee ID: "))
        emp_name = input("Enter Employee Name: ")
        salary = float(input("Enter Salary: "))
        job_title = input("Enter Job Title: ")
        dept_id = int(input("Enter Department ID: "))

        manager_input = input("Enter Manager ID (or leave blank): ")
        manager_id  = int(manager_input) if manager_input.strip() else None
        
        query = """INSERT INTO employee_pdbc
                (emp_id, emp_name, salary, job_title, dept_id, manager_id)
                VALUES(%s,%s,%s,%s,%s,%s)"""
        values = (emp_id, emp_name, salary, job_title, dept_id, manager_id)
        cur.execute(query,values)
        conn.commit()

        if cur.rowcount >0:
            print("Employee inserted successfully.")

    elif choice == 3:
        query = """ select e.emp_id,e.emp_name,e.job_title,e.salary,d.dept_name,d.location
            from employee_pdbc e 
            inner join department_pdbc d 
            where e.dept_id = d.dept_id"""
        cur.execute(query)
   
        employees = cur.fetchall()
        print("="*30)
        for emp in employees:
            print(emp)

        print("="*30)

    elif choice == 4:
        searchname = input("Enter employee name to search:")
        query = "select * from employee_pdbc where emp_name like %s"

        cur.execute(query,('%'+searchname+'%',))
        employee = cur.fetchall()
        print("------------searched    employee----------")
        for emp in employee:
            print(emp)
        print("=======================================")


    elif choice == 5:
        emp_id = int(input("Enter Employee ID: "))
        newsalary = float(input("Enter New Salary: "))

        query = """update employee_pdbc set salary = %s where emp_id = %s"""
        cur.execute(query,(newsalary,emp_id))
        conn.commit()

        if cur.rowcount >0:
            print("Employee salary updated successfully.")

    elif choice == 6:
        emp_id = int(input("Enter Employee ID: "))
        newdept_id = int(input("Enter New Department ID: ")) 

        query = """update employee_pdbc set dept_id = %s where emp_id = %s"""
        cur.execute(query,(newdept_id,emp_id))
        conn.commit()
        
        if cur.rowcount >0:
            print("Employee department updated successfully.")


    elif choice == 7:
        emp_id = int(input("Enter Employee ID: "))
        query = """delete from employee_pdbc where emp_id = %s"""
        cur.execute(query,(emp_id,))

        conn.commit()
        if cur.rowcount > 0:
            print("Employee deleted successfully.")
        else:
            print("Employee ID not found.")
    elif choice == 8:
        query = """select d.dept_name , count(*) as `Employee Count`
                from employee_pdbc e 
                inner join department_pdbc d
                on e.dept_id = d.dept_id
                group by dept_name"""
        cur.execute(query)

        result = cur.fetchall()
        print("-"*30)
        for row in result:
            print(row)
        print("-"*30)

    elif choice == 9:
        query = """select d.dept_id,d.dept_name ,avg(e.salary) as `AVERAGE salary`
            from employee_pdbc e
            inner join department_pdbc d
            on e.dept_id = d.dept_id
            group by d.dept_id,d.dept_name
            order by d.dept_id asc"""
        cur.execute(query)

        result = cur.fetchall()
        print("-"*30)
        for row in result:
            print(row)
        print("-"*30)


    elif choice == 10:
        query = """select e.emp_id,e.emp_name,e.salary
        from employee_pdbc e
        where e.salary > (select avg(salary) from employee_pdbc)"""

        cur.execute(query)

        result = cur.fetchall()
        print("-"*30)
        for row in result:
            print(row)
        print("-"*30)

    elif choice == 11:
        query = """SELECT e.emp_id, e.emp_name, d.dept_name, e.salary
                FROM employee_pdbc e
                INNER JOIN department_pdbc d
                    ON e.dept_id = d.dept_id
                WHERE e.salary > (
                    SELECT AVG(e2.salary)
                    FROM employee_pdbc e2
                    WHERE e2.dept_id = e.dept_id
                )"""

        
        cur.execute(query)

        result = cur.fetchall()
        print("-"*30)
        for row in result:
            print(row)
        print("-"*30)

    elif choice == 12:
        query = """SELECT emp_id, emp_name, salary
            FROM employee_pdbc
            WHERE dept_id = (
                SELECT dept_id
                FROM department_pdbc
                WHERE dept_name = 'IT'
            )"""
        cur.execute(query)

        result = cur.fetchall()
        print("-"*30)
        for row in result:
            print(row)
        print("-"*30)

    elif choice == 13:
        query = """ SELECT d.dept_name ,count(*) 
                FROM employee_pdbc e
                INNER JOIN department_pdbc d
                    ON e.dept_id = d.dept_id 
                group by d.dept_id,d.dept_name
                having count(*)>1"""          
        cur.execute(query)

        result = cur.fetchall()
        print("-"*30)
        for row in result:
            print(row)
        print("-"*30)
      

    elif choice == 14:
        query = """select e.emp_name,m.emp_name
            from employee_pdbc e
            left join employee_pdbc m
            on e.manager_id = m.emp_id"""
        cur.execute(query)

        result = cur.fetchall()
        print("-"*30)
        for row in result:
            print(row)
        print("-"*30)
      
    elif choice == 15:
        query = """select d.dept_id,d.dept_name 
        from department_pdbc d
        left join employee_pdbc e
        on e.dept_id = d.dept_id
        where e.dept_id is null"""

    elif choice == 16:
        try:
            emp_id = int(input("Enter Employee ID: "))
            emp_name = input("Enter Employee Name: ")
            salary = float(input("Enter Salary: "))
            job_title = input("Enter Job Title: ")
            dept_id = int(input("Enter Department ID: "))

            manager_input = input("Enter Manager ID (or leave blank): ")
            manager_id = int(manager_input) if manager_input.strip() else None

            query = """INSERT INTO employee_pdbc
            (emp_id, emp_name, salary, job_title, dept_id, manager_id)
            VALUES (%s, %s, %s, %s, %s, %s)"""

            values = (emp_id, emp_name, salary, job_title, dept_id, manager_id)

            cur.execute(query, values)
            conn.commit()

            print("Employee inserted successfully.")

        except mysql.connector.IntegrityError:
            conn.rollback()
            print("Employee could not be inserted because the department ID or manager ID does not exist.")


    elif choice == 16:
        print("Exiting Company Employee Management System...")
        break

    else:
        print("Invalid choice. Please try again.")