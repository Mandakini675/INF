create table product(
    product_id int PRIMARY KEY AUTO_INCREMENT,
    product_name VARCHAR(50),
    category VARCHAR(50),
    brand VARCHAR(50),
    price int,
    quantity int
    );

INSERT INTO product(product_name,category,brand,price,quantity) VALUES
    ('Laptop', 'Electronics', 'Dell', 55000, 10),
    ('Smartphone', 'Electronics', 'Samsung', 25000, 15),
    ('Keyboard', 'Accessories', 'Logitech', 1500, 25),
    ('Mouse', 'Accessories', 'HP', 800, 30),
    ('Monitor', 'Electronics', 'LG', 18000, 12),
    ('Headphones', 'Accessories', 'Sony', 3000, 20),
    ('Printer', 'Electronics', 'Canon', 12000, 8),
    ('Tablet', 'Electronics', 'Lenovo', 22000, 14),
    ('Webcam', 'Accessories', 'Logitech', 2500, 18),
    ('Speaker', 'Accessories', 'JBL', 4500, 16);

desc  product;

select * from product;

CREATE TABLE student (
    student_id INT PRIMARY KEY AUTO_INCREMENT ,
    student_name VARCHAR(50) ,
    age INT,
    course VARCHAR(50),
    city VARCHAR(50),
    marks INT
);    

insert into student(student_name,age,course,city,marks) VALUES
    ("Rahul Sharma", 21 ," Python", "Indore", 85),
    ("priya verma ",22,"java","bhopal",78),
    ("Amit Singh" ,20,"Python","Indore" ,92),
    ("Neha Patel", 23, "Java"," Pune", 81),
    ("Rohit Mehta", 21,"Python","Mumbai", 88),
    ("Sneha Jain",22," Java","Indore", 76),
    ("Karan Gupta", 20,"Python","Delhi",95),
    ("Pooja Mishra", 23, "Java","Bhopal", 84),
    ("Ankit Tiwari",21,"Python","Pune",79),
    ("Riya Kapoor",22,"Java","Mumbai",91)

DESC student;

SELECT * from student;
