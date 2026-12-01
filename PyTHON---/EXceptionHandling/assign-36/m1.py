class InvalidQuantityException(Exception):
    pass 

class Book:
    def __init__(self,book_id,book_title,author_name,price,quantity):
        self.book_id = book_id
        self.book_title = book_title 
        self.author_name = author_name
        self.price = price 
        self.quantity = quantity 
    
    def purchase(self,quantity):
        if quantity>self.quantity:
            raise InvalidQuantityException("Quantity not available")
        else:
            return f"Quantity Available :{self.quantity-quantity}" 

book_id=input("Enter Book ID:")
book_title = input("Enter Book Title:")
author_name = input("Enter Author Name:")
price = int(input("Enter Price:"))
quantity = int(input("Enter Available Quantity:"))

b1 = Book(book_id,book_title,author_name,price,quantity)

purc = int(input("Enter Quantity to Purchase:"))
try:
   
    print(b1.purchase(purc))
except InvalidQuantityException as e:
    print(e)