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

    print("\n===== ONLINE SHOPPING ORDER MANAGEMENT =====")
    print("1. Add Customer")
    print("2. Add Product")
    print("3. Place Order")
    print("4. Display All Orders")
    print("5. Search Customer by Name")
    print("6. Update Product Price")
    print("7. Update Order Status")
    print("8. Delete Order")
    print("9. Customer-wise Total Purchase")
    print("10. Products Above Average Price")
    print("11. Customers Who Placed Orders")
    print("12. Customers Who Have Not Placed Orders")
    print("13. EXIT ")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        customer_id = int(input("Enter Customer ID:"))
        customer_name = input("Enter Customer Name: ")
        city = input("Enter City:")
        email = input("Enter Email: ")

        query = """INSERT INTO customer_order_pdbc
            (customer_id, customer_name, city, email)
            VALUES(%s,%s,%s,%s)"""
        values = (customer_id,customer_name,city,email)

        cur.execute(query,values)
        conn.commit()
        if cur.rowcount > 0:
            print("Customer inserted successfully.")

    elif choice == 2:
        product_id = int(input("Enter product ID:"))
        product_name = input("Enter Product Name: ")
        category = input("Enter Category:")
        price = float(input("Enter Price: "))
        stock = int(input("Enter Stock:"))

        query = """INSERT INTO product_order_pdbc
            (product_id, product_name, category, price, stock)
            VALUES(%s,%s,%s,%s,%s)"""
        values = (product_id, product_name, category, price, stock)

        cur.execute(query,values)
        conn.commit()
        print("Product inserted successfully.")

    elif choice == 3:
        try:
            order_id = int(input("Enter Order ID: "))
            customer_id = int(input("Enter Customer ID: "))  
            product_id = int(input("Enter Product ID: "))
            quantity = int(input("Enter Quantity: "))
            order_status = input("Enter Order Status:")

            query = """INSERT INTO customer_order_details
                (order_id, customer_id, product_id, quantity, order_status)
                VALUES(%s,%s,%s,%s,%s)"""
            values = (order_id, customer_id, product_id, quantity, order_status)

            cur.execute(query,values)
            conn.commit()
            print("Order placed successfully.")

        except mysql.connector.Error as err:
            conn.rollback()
            print("Order could not be inserted because the customer ID does not exist in the parent table.")
            print("Database Error:", err)

        
    elif choice == 4:

        query = """SELECT 
                        o.order_id,
                        c.customer_name,
                        p.product_name,
                        o.quantity,
                        p.price,
                        (o.quantity * p.price) as Amount ,
                        o.order_status
                FROM customer_order_details o
                
                left join customer_order_pdbc c
                on o.customer_id = c.customer_id
                
                left join product_order_pdbc p
                on o.product_id = p.product_id"""
        cur.execute(query)

        orders = cur.fetchall()
        print("Order ID | Customer | Product | Quantity | Price | Amount | Status")

        if orders:
            for order in orders:
                print(order)
        else:
            print("No Orders Found")
    elif choice == 5:
        searchname = input("Enter customer name to search:")
        query = "select * from customer_order_pdbc where customer_name like %s"

        cur.execute(query,('%'+searchname+'%',))
        customers = cur.fetchall()
        print("------------searched customers----------")
        for customer in customers:
            print(customer)
        print("=======================================")

    elif choice == 6:
        product_id = int(input("Enter Product ID: "))
        newprice = int(input("Enter New Price: "))
        query = """update product_order_pdbc
                set price = %s where product_id = %s
                    """
        values =(newprice,product_id)
        cur.execute(query,values)
        conn.commit()
        if cur.rowcount > 0:
            print("Product price updated successfully.")
        else:
            print("Product ID not found or price unchanged.")


    elif choice == 7:
        order_id = int(input("Enter Order ID: "))
        new_status = input("Enter New Status: ")

        query = """update customer_order_details
                set order_status = %s where order_id = %s
        """
        cur.execute(query,(new_status,order_id))

        conn.commit()

        if cur.rowcount>0:
            print("Order status updated successfully.")
        else:
            print("order id not found or status unchanged")


    elif choice == 8:
        order_id = int(input("Enter Order ID: "))
        query =  "Delete from customer_order_details where order_id  = %s"
        cur.execute(query,(order_id,))
        conn.commit()

        if cur.rowcount > 0:
            print("Order deleted successfully.")
        else:
            print("Order ID not found.")

    elif choice == 9:

        query = """ select c.customer_id,c.customer_name,sum(p.price*o.quantity) as `Total Purchase Amount`
                    FROM customer_order_details o
                
                inner join customer_order_pdbc c
                on o.customer_id = c.customer_id
                
                inner join product_order_pdbc p
                on o.product_id = p.product_id
                group by c.customer_id,c.customer_name
                order by c.customer_id asc
                """
        cur.execute(query)
        result = cur.fetchall()
        print("-"*40)
        for row in result:
            print(row)
        print("-"*40)

    elif choice == 10:
        
        query = """select p.product_id,p.product_name,p.price
                from product_order_pdbc p 
                where p.price > (select avg(price) from product_order_pdbc )"""
        cur.execute(query)
        result = cur.fetchall()
        print("-"*40)
        for row in result:
            print(row)
        print("-"*40)



    elif choice == 11:

        query = """SELECT customer_id, customer_name
            FROM customer_order_pdbc
            WHERE customer_id IN (
                SELECT customer_id
                FROM customer_order_details
            )"""

        cur.execute(query)

        result = cur.fetchall()
        
        print("-"*40)
        for row in result:
            print(row)
        print("-"*40)

        """SELECT c.customer_id, c.customer_name
        FROM customer_order_pdbc c
        WHERE EXISTS (
            SELECT 1
            FROM customer_order_details co
            WHERE co.customer_id = c.customer_id
        )"""
    elif choice == 12:
        query = """select c.customer_id,c.customer_name 
            from customer_order_pdbc c
            where not exists(select o.customer_id from customer_order_details o
            where c.customer_id = o.customer_id)"""
        QUERY2 = """SELECT c.customer_id, c.customer_name
                        FROM customer_order_pdbc c
                        LEFT JOIN customer_order_details o
                            ON c.customer_id = o.customer_id
                        WHERE o.customer_id IS NULL"""
        cur.execute(query)
        result = cur.fetchall()
        for data in result:
            print(data)
        print("="*20)

    elif choice == 13:
        print("Thank uuuuuuuu for using our system")
        break

    else:
        print("Invalid choice. Please try again.")