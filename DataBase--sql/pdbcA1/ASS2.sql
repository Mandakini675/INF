-- Active: 1794506744958@@127.0.0.1@3306@ass2
CREATE DATABASE ASS2;
USE ass2;
CREATE TABLE customer_order_pdbc (
    customer_id INT PRIMARY KEY,
    customer_name VARCHAR(60),
    city VARCHAR(40),
    email VARCHAR(80)
);

INSERT INTO customer_order_pdbc
(customer_id, customer_name, city, email)
VALUES
(1, 'Amit', 'Indore', 'amit@gmail.com'),
(2, 'Priya', 'Bhopal', 'priya@gmail.com'),
(3, 'Rahul', 'Indore', 'rahul@gmail.com'),
(4, 'Neha', 'Ujjain', 'neha@gmail.com'),
(5, 'Karan', 'Dewas', 'karan@gmail.com');

USE ass1;

CREATE TABLE product_order_pdbc (
    product_id INT PRIMARY KEY,
    product_name VARCHAR(80),
    category VARCHAR(40),
    price DECIMAL(10,2),
    stock INT
);

INSERT INTO product_order_pdbc
(product_id, product_name, category, price, stock)
VALUES
(101, 'Laptop', 'Electronics', 55000.00, 10),
(102, 'Mouse', 'Electronics', 800.00, 50),
(103, 'Keyboard', 'Electronics', 1500.00, 30),
(104, 'Notebook', 'Stationery', 100.00, 100),
(105, 'Monitor', 'Electronics', 12000.00, 15),
(106, 'Pen', 'Stationery', 20.00, 200);

USE ass1;

CREATE TABLE customer_order_details (
    order_id INT PRIMARY KEY,
    customer_id INT,
    product_id INT,
    quantity INT,
    order_status VARCHAR(30),

    FOREIGN KEY (customer_id)
        REFERENCES customer_order_pdbc(customer_id),

    FOREIGN KEY (product_id)
        REFERENCES product_order_pdbc(product_id)
);

INSERT INTO customer_order_details
(order_id, customer_id, product_id, quantity, order_status)
VALUES
(1001, 1, 101, 1, 'Delivered'),
(1002, 1, 102, 2, 'Delivered'),
(1003, 2, 103, 1, 'Shipped'),
(1004, 3, 105, 2, 'Delivered'),
(1005, 3, 104, 5, 'Pending'),
(1006, 4, 101, 1, 'Pending'),
(1007, 5, 106, 10, 'Delivered');

SHOW CREATE TABLE customer_order_details;

-- 1. Remove the existing foreign key
ALTER TABLE customer_order_details
DROP FOREIGN KEY customer_order_details_ibfk_1;

ALTER TABLE customer_order_details
DROP FOREIGN KEY customer_order_details_ibfk_2;
--2.add again 

ALTER TABLE customer_order_details
ADD FOREIGN KEY (customer_id)
REFERENCES customer_order_pdbc(customer_id)
ON DELETE CASCADE;

ALTER TABLE customer_order_details
ADD FOREIGN KEY (product_id)
REFERENCES product_order_pdbc(product_id)
ON DELETE CASCADE;
select * from customer_order_pdbc;
SELECT * FROM product_order_pdbc;



--------------------------------this is for another COMPANY DEPARTMENT AND EMPLOYEE ANALYSIS SYSTEM


-- =========================================
-- 1. CREATE DATABASE
-- =========================================
CREATE DATABASE IF NOT EXISTS employee_management_pdbc;

-- 2. SELECT DATABASE
USE employee_management_pdbc;


-- =========================================
-- 2. CREATE DEPARTMENT TABLE
-- =========================================

CREATE TABLE department_pdbc (
    dept_id INT PRIMARY KEY,
    dept_name VARCHAR(50),
    location VARCHAR(40)
);


-- =========================================
-- 3. INSERT DEPARTMENT DATA
-- =========================================

INSERT INTO department_pdbc
(dept_id, dept_name, location)
VALUES
(1, 'IT', 'Indore'),
(2, 'HR', 'Bhopal'),
(3, 'Finance', 'Indore'),
(4, 'Sales', 'Ujjain'),
(5, 'Training', 'Dewas');

show tables;
-- =========================================
-- 4. CREATE EMPLOYEE TABLE
-- =========================================

CREATE TABLE employee_pdbc (
    emp_id INT PRIMARY KEY,
    emp_name VARCHAR(60),
    salary DECIMAL(10,2),
    job_title VARCHAR(50),
    dept_id INT,
    manager_id INT NULL,

    FOREIGN KEY (dept_id)
        REFERENCES department_pdbc(dept_id)
        on delete cascade,

    FOREIGN KEY (manager_id)
        REFERENCES employee_pdbc(emp_id)
        on delete CASCADE
);


-- =========================================
-- 5. INSERT EMPLOYEE DATA
-- =========================================

INSERT INTO employee_pdbc
(emp_id, emp_name, salary, job_title, dept_id, manager_id)
VALUES
(101, 'Amit', 70000.00, 'Developer', 1, NULL),
(102, 'Priya', 55000.00, 'Tester', 1, 101),
(103, 'Rahul', 90000.00, 'Manager', 1, NULL),
(104, 'Neha', 45000.00, 'HR Executive', 2, NULL),
(105, 'Karan', 80000.00, 'Finance Manager', 3, NULL),
(106, 'Anjali', 50000.00, 'Accountant', 3, 105),
(107, 'Vijay', 40000.00, 'Sales Executive', 4, NULL),
(108, 'Pooja', 60000.00, 'Trainer', 5, NULL);


-- =========================================
-- 6. VERIFY DEPARTMENT TABLE
-- =========================================

SELECT * FROM department_pdbc;


-- =========================================
-- 7. VERIFY EMPLOYEE TABLE
-- =========================================

SELECT * FROM employee_pdbc;

SELECT DATABASE();

SHOW TABLES FROM ass2;

SHOW CREATE TABLE ass2.department_pdbc;