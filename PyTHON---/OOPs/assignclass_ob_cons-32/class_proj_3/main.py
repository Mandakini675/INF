from models.prod import Product

products = []

# Take details of 5 products
for i in range(5):
    print(f"\nEnter details for Product {i + 1}")

    product_id = int(input("Enter Product Id: "))
    product_name = input("Enter Product Name: ")
    price = float(input("Enter Price: "))
    quantity = int(input("Enter Quantity: "))

    product = Product(product_id, product_name, price, quantity)
    products.append(product)


# Display all products
print("\nAll Products:")

for product in products:
    print(
        product.product_id,
        product.product_name,
        product.price,
        product.quantity
    )


# Calculate total value of each product
print("\nProduct Total Values:")

for product in products:
    print(f"{product.product_name} = {product.total_value():.0f}")


# Display products whose quantity is less than 10
print("\nLow Stock Products:")

for product in products:
    if product.quantity < 10:
        print(product.product_name)


# Find product having highest price
highest_price_product = products[0]

for product in products:
    if product.price > highest_price_product.price:
        highest_price_product = product

print("\nHighest Price Product:")
print(
    f"{highest_price_product.product_name} = "
    f"{highest_price_product.price:.0f}"
)


# Calculate total inventory value
total_inventory_value = 0

for product in products:
    total_inventory_value += product.total_value()

print("\nTotal Inventory Value:")
print(f"{total_inventory_value:.0f}")


# Search product using Product Id
search_id = int(input("\nSearch Product Id: "))

found_product = None

for product in products:
    if product.product_id == search_id:
        found_product = product
        break

if found_product is not None:
    print("\nProduct Found:")
    print(
        found_product.product_id,
        found_product.product_name,
        f"{found_product.price:.0f}",
        found_product.quantity
    )
else:
    print("\nProduct Not Found")