-- Active: 1794506744958@@127.0.0.1@3306@ass1
-----ass question 1 tale
CREATE DATABASE Ass1;

use Ass1;
CREATE Table if NOT exists student_pdbc(
    sid INT PRIMARY KEY,
    sname VARCHAR(50),
    course VARCHAR(50),
    fees DECIMAL(10,2),
    city VARCHAR(50)
);
INSERT INTO student_pdbc 
VALUES
(101, 'Amit', 'Python', 15000.00, 'Indore'),
(102, 'Priya', 'Java', 18000.00, 'Bhopal'),
(103, 'Rahul', 'Python', 15000.00, 'Indore'),
(104, 'Neha', 'Java', 18000.00, 'Ujjain'),
(105, 'Karan', 'MERN', 20000.00, 'Indore');





--->>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>
-----------------ass question 2 table
CREATE Table employee_pdbc(
    eid INT PRIMARY KEY,
    ename VARCHAR(50),
    department VARCHAR(40),
    salary DECIMAL(10,2),
    city VARCHAR(30)
);
USE ass1;

INSERT INTO employee_pdbc (eid, ename, department, salary, city)
VALUES
(201, 'Amit', 'IT', 45000.00, 'Indore'),
(202, 'Priya', 'HR', 40000.00, 'Bhopal'),
(203, 'Rahul', 'IT', 55000.00, 'Indore'),
(204, 'Neha', 'Finance', 50000.00, 'Ujjain'),
(205, 'Karan', 'IT', 60000.00, 'Indore');

show tables;
---------------ass question 3 table

USE ass1;

CREATE TABLE product_pdbc (
    pid INT PRIMARY KEY,
    pname VARCHAR(60),
    category VARCHAR(40),
    price DECIMAL(10,2),
    quantity INT
);

INSERT INTO product_pdbc
(pid, pname, category, price, quantity)
VALUES
(301, 'Laptop', 'Electronics', 55000.00, 10),
(302, 'Mouse', 'Electronics', 800.00, 50),
(303, 'Keyboard', 'Electronics', 1500.00, 30),
(304, 'Notebook', 'Stationery', 100.00, 100),
(305, 'Pen', 'Stationery', 20.00, 200);

