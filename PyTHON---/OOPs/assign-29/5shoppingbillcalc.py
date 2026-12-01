
# Assignment 5: Shopping Bill Calculator

#  A retail shop wants to calculate the total bill for a customer.

# Create a class ShoppingBill with the following attributes:

# Product name

# Product price

# Quantity

# Discount percentage

# GST percentage

# Create the following methods:

# calculate_subtotal() – Calculate price × quantity.

# calculate_discount() – Calculate the discount amount.

# calculate_gst() – Calculate GST on the discounted amount.

# calculate_final_bill() – Calculate the final payable amount.

# display_bill() – Display the complete bill details.

# Formula:

# Subtotal = Price × Quantity
# Discounted Amount = Subtotal - Discount
# GST = Discounted Amount × GST Percentage / 100
# Final Bill = Discounted Amount + GST

class ShoppingBill:
    def __init__(self,name,pr,quan,disc,gst):
       self.product_name=name
       self.product_price = pr
       self.quantity = quan 
       self.discount_percentage = disc 
       self.gst_percentage = gst 


    def calculate_subtotal(self):
        return self.product_price*self.quantity


    def calculate_discount(self):
        return (self.calculate_subtotal()*self.discount_percentage)/100
    
    def calculate_gst(self):
        subtotal = self.calculate_subtotal()
        discount = self.calculate_discount()
        discounted_amount = subtotal - discount
        return discounted_amount * self.gst_percentage / 100

    def calculate_final_bill(self):
        subtotal = self.calculate_subtotal()
        discount = self.calculate_discount()
        discounted_amount = subtotal - discount
        gst = self.calculate_gst()

        return discounted_amount + gst

    def display_bill(self):

        print("Product Name        :", self.product_name)
        print("Product Price       :", self.product_price)
        print("Quantity             :", self.quantity)
        print("Discount Percentage  :", self.discount_percentage)
        print("GST Percentage       :", self.gst_percentage)
        print("Subtotal             :", self.calculate_subtotal())
        print("Discount Amount      :", self.calculate_discount())
        print("GST Amount           :", self.calculate_gst())
        print("Final Bill           :", self.calculate_final_bill())

s1 = ShoppingBill("Mobile",25000,3,10,4)
# s1.calculate_subtotal()
# s1.calculate_discount()
# s1.calculate_gst()
# s1.calculate_final_bill()
s1.display_bill()