with open("orders.txt","w") as f:
    n = int(input("Enter number of orders: "))
    for i in range(n):
        order_id = input("Enter Order ID: ")
        customer = input("Enter Customer Name: ")
        product = input("Enter Product: ")
        quantity = int(input("Enter Quantity: "))
        price = float(input("Enter Price: "))

        f.write(f"{order_id},{customer},{product},{quantity},{price}\n")
try:
    with open("orders.txt", "r") as f:

        highest_total = 0
        highest_order = None

        print("\nOrder Details")
        print("--------------------------------")

        for line in f:

            parts = line.strip().split(",")
            """using strip to remove next line associated with each"""
            order_id = parts[0]
            customer = parts[1]
            product = parts[2]
            quantity = int(parts[3])
            price = float(parts[4])

            total = quantity * price

            print(
                f"{order_id} {customer} {product} "
                f"Quantity: {quantity} Total: {total:.0f}"
            )

            if total > highest_total:
                highest_total = total
                highest_order = (order_id, customer)

        print("\nHighest Order:")
        print(f"Order ID: {highest_order[0]}")
        print(f"Customer: {highest_order[1]}")
        print(f"Total Amount: {highest_total:.0f}")
        print("================")

except FileNotFoundError:
    print("File is not found here...")