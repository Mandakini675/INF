import mysql.connector

conn = mysql.connector.connect(
    host = 'localhost',
    port = 3306,
    user = 'root',
    password = 'Mandakini@19',
    database = 'Ass1'
)

cur = conn.cursor()
while True:
    print("\n===== PRODUCT INVENTORY SYSTEM =====")
    print("1. Add Product")
    print("2. Display All Products")
    print("3. Search Product by Name")
    print("4. Update Product Price")
    print("5. Delete Product")
    print("6. Exit")


    choice = int(input("\nEnter your choice: "))

    if choice == 1:
        pid = int(input("Enter Product ID: "))
        pname = input("Enter Product Name: ")
        category = input("Enter Category: ")
        price = int(input("Enter price: "))
        quantity = input("Enter Quantity: ")

        query = """Insert into Product_pdbc 
                values(%s,%s,%s,%s,%s)"""
        values = (pid,pname,category,price,quantity)

        cur.execute(query,values)
        conn.commit()
        print("Product added successfully")

    elif choice == 2:

        query = "select * from Product_pdbc"

        cur.execute(query)
        data = cur.fetchall()

        print("-------------------")
        for row in data:
            print(row)
        print("-------------------")

    elif choice == 3:
        search = input("Enter name to search:")
        query = "SELECT * FROM Product_pdbc where pname like %s"

        cur.execute(query,('%' + search + '%',))
        records = cur.fetchall()

        if records:
            for row in records:
                print(row)
        else:
            print("Product Not Found")

    elif choice == 4:
        pid = int(input("Enter Product ID:"))
        newprice = int(input("Enter New price:"))

        query = "UPDATE Product_pdbc set price = %s where pid = %s"
        values = (newprice,pid)

        cur.execute(query,values)

        conn.commit()

        
    elif choice == 5:
        pid = int(input("Enter Product ID to delete:"))

        query = "DELETE FROM Product_pdbc where pid = %s"
        cur.execute(query,(pid,))
        conn.commit()

        if cur.rowcount > 0:
            print("Product deleted successfully.")
        else:
            print("Product ID not found.")

    elif choice == 6:
        print("Exiting  Product Inventory System...")
        break

    else:
        print("Invalid choice. Please try again.")


cur.close()
conn.close()
