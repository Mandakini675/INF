create table employee(
    emp_id int primary key,
    emp_name varchar (50),
    department varchar(30),
    salary decimal(10,2),
    experience int);

insert into employee
VALUES(101,"Amit","IT",45000,3),
(102,"Rahul","HR",35000,5),
(103,"Priya","IT",60000,7),
(104,"Neha","Finance",50000,4),
(105,"Rohit","IT",30000,2);