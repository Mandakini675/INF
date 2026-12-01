create database A11;
USE A11;

create table department(
    department_id int PRIMARY KEY,
    department_name VARCHAR(50)
);

CREATE Table employees(
    emp_id int PRIMARY KEY AUTO_INCREMENT,
    emp_name VARCHAR(40),
    dept_id int 
);

INSERT into department
VALUES
(101,'HR'),
(102,'IT'),
(103,'Finance');

INSERT INTO department(department_id) VALUES(104);
select * from department;
select * from employees;
ALTER TABLE employees add FOREIGN KEY(dept_id) REFERENCES department(department_id);
INSERT INTO employees(
    emp_name,dept_id
)VALUES
('alice',101),
('Bob',102),
('Charlie',103),
('David',101)

INSERT into employees(emp_name,dept_id)values('Nayan',104);


-- Write a query to display employees and their corresponding department names using INNER JOIN.

select emp_name,department_name from employees as e inner join department as d on e.dept_id
= d.department_id; 


-- Modify the query to display only employees who belong to the "HR" department.

select emp_name,department_name from employees as e inner join department as d on e.dept_id
= d.department_id where department_name='HR'; 


-- Write a query using LEFT JOIN to display all employees and their department names, including employees with no department.
SELECT e.emp_name,d.department_name from department as d left join employees as e on e.dept_id= d.department_id; 


-- Modify the query to count how many employees are without a department.

SELECT emp_name,department_name,count(employee_id) from department as d left join employees as e on e.dept_id= d.department_id where d.department_name is  NULL group by d.department_name; 
