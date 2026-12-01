from bookmanagment.books import Book 

books = []

# 1. Take details of 5 books from the user.
for i in range(5):
      book_id = input("Enter id of book ") 
      book_name = input("Enter book name ") 
      author = input("Enter the books author name ") 
      price = int(input("Enter the price "))
    #   2. Create Book objects.
      book = Book(book_id,book_name,author,price) 
    #   3. Store all Book objects in a list.
      books.append(book)

# 4. Display all books.

print("----------------")
for each_b in books: 
    print(each_b.book_id,each_b.book_name,each_b.author,each_b.price)

    
# 5. Search a book using Book Id.

search = input("Enter the id to search")
for b in books:
    if b.book_id == search:
        print(b.book_id,b.book_name,b.author,b.price)
        break
else:
    print(
        "no book found "
    )
# 6. Display all books written by a particular author.

search = input("Enter the author to search")
for b in books:
    if b.author == search:
        print(b.book_id,b.book_name,b.author,b.price)
        

# 7. Display books whose price is greater than 500.
for b in books:
    if b.price >=500:
        print(b.book_name)
        

# 8. Find the most expensive book.
highestprice = 0
for b in books:
    if b.price>highestprice:
        highestprice = b.price
        saved = b
print("Most expensive book ")
print(b.book_id,b.book_name,b.author,b.price)
       
# 9. Calculate average price of all books.
total = 0
for b in books:
    total+=b.price
print("Average price --",total/len(books))

# 101 Java Programming James 650
# 102 Python Basics Mark 550
# 103 MySQL Guide John 450
# 104 Advanced Java James 800
# 105 DSA in Python Robert 700

# EXPECTED OUTPUT:

# All Books:
# 101 Java Programming James 650
# 102 Python Basics Mark 550
# 103 MySQL Guide John 450
# 104 Advanced Java James 800
# 105 DSA in Python Robert 700

# Books by James:
# 101 Java Programming 650
# 104 Advanced Java 800

# Books with price greater than 500:
# Java Programming
# Python Basics
# Advanced Java
# DSA in Python

# Most Expensive Book:
# Advanced Java = 800

# Average Price:
# 630

