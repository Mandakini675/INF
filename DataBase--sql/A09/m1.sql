show DATABASES;
use employee_management2;
show tables;

create table department(dep_id int primary key,
    dep_name varchar(20) unique not null

);

create table employees1(
    emp_id int unique,
    name VARCHAR(30),
    salary decimal(10,2) not null,
    department_id int,
    Foreign Key (department_id) REFERENCES department(dep_id)

);

insert into department values(01,'cs'),(02,'it'),(03,'EC');

insert into employees1 values(101,'mahek',45000,01),
    (102,'nayan',90000,01),
    (104,'nandu',50000,02);

delete from department where dep_id=1;