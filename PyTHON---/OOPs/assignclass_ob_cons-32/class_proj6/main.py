211
from models.customer import Customer


customers = []


# Take details of 5 customers
for i in range(5):

    print(f"\nEnter details for Customer {i + 1}")

    customer_id = int(input("Enter Customer Id: "))
    customer_name = input("Enter Customer Name: ")
    city = input("Enter City: ")
    purchase_amount = float(input("Enter Purchase Amount: "))

    customer = Customer(
        customer_id,
        customer_name,
        city,
        purchase_amount
    )

    customers.append(customer)


# Display all customers
print("\nAll Customers:")

for customer in customers:
    customer.display()


# Display customers from a particular city
search_city = input("\nEnter city to search: ")

print(f"\nCustomers from {search_city}:")

for customer in customers:
    if customer.city.lower() == search_city.lower():
        print(
            customer.customer_id,
            customer.customer_name,
            customer.purchase_amount
        )


# Display customers whose purchase amount is greater than 10000
print("\nCustomers with purchase amount greater than 10000:")

for customer in customers:
    if customer.purchase_amount > 10000:
        print(
            customer.customer_id,
            customer.customer_name,
            customer.purchase_amount
        )


# Find customer having highest purchase amount
highest_customer = customers[0]

for customer in customers:
    if customer.purchase_amount > highest_customer.purchase_amount:
        highest_customer = customer


print("\nHighest Purchase Customer:")
print(
    highest_customer.customer_id,
    highest_customer.customer_name,
    highest_customer.purchase_amount
)


# Calculate total sales
total_sales = 0

for customer in customers:
    total_sales += customer.purchase_amount

print("\nTotal Sales:")
print(f"{total_sales:.0f}")


# Calculate average purchase amount
average_purchase = total_sales / len(customers)

print("\nAverage Purchase Amount:")
print(f"{average_purchase:.0f}")


# Search customer using Customer Id
search_id = int(input("\nSearch Customer Id: "))

found_customer = None

for customer in customers:
    if customer.customer_id == search_id:
        found_customer = customer
        break


if found_customer is not None:

    print("\nCustomer Found:")
    found_customer.display()

else:
    print("\nCustomer Not Found")