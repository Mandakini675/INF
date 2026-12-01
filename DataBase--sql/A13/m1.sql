-- Active: 1794506744958@@127.0.0.1@3306@a13
create DATABASE A13;
use A13;
CREATE TABLE department(dept_id int,dept_name varchar(30));
INSERT INTO department values(1,'HR'),
    (2, 'IT'),
    (3, 'Finance'),
    (4, 'Sales'),
    (5, 'Marketing'),
    (6, 'Research'),
    (7, 'Admin');
ALTER TABLE department add primary key(dept_id);
CREATE TABLE employee (
    emp_id INT PRIMARY KEY,
    emp_name VARCHAR(30),
    salary DECIMAL(10,2),
    dept_id INT,
    manager_id INT,
    FOREIGN KEY (dept_id) REFERENCES department(dept_id),
    FOREIGN KEY (manager_id) REFERENCES employee(emp_id)
);
INSERT INTO employee (emp_id, emp_name, salary, dept_id, manager_id)
VALUES
(101, 'Amit', 60000, 1, NULL),
(102, 'Rahul', 50000, 2, 101),
(103, 'Priya', 42000, 2, 101),
(104, 'Neha', 65000, 3, 101),
(105, 'Rohit', 35000, 3, 104),
(106, 'Sneha', 45000, 4, 104),
(107, 'Karan', 55000, 4, 104),
(108, 'Pooja', 30000, 1, 101),
(109, 'Vijay', 75000, 2, 102),
(110, 'Ankit', 32000, 5, 102),
(111, 'Meena', 68000, 3, 104),
(112, 'Arjun', 25000, 5, 110),
(113, 'Tara', 40000, NULL, 102);
CREATE TABLE project (
    project_id INT PRIMARY KEY,
    project_name VARCHAR(50),
    dept_id INT,
    budget INT,
    FOREIGN KEY (dept_id) REFERENCES department(dept_id)
);
INSERT INTO project (project_id, project_name, dept_id, budget)
VALUES
(201, 'Payroll System', 1, 200000),
(202, 'Website Development', 2, 500000),
(203, 'Banking Application', 3, 700000),
(204, 'CRM System', 4, 300000),
(205, 'Inventory System', 5, 150000),
(206, 'AI Research', 6, 900000),
(207, 'Mobile Application', 2, 250000);

create TABLE employee_project(
    emp_id int ,
    project_id int,
    hours_worked int,
    PRIMARY KEY(emp_id,project_id),
    Foreign Key (emp_id) REFERENCES employee(emp_id),
    Foreign Key (project_id) REFERENCES project(project_id)   
);
INSERT INTO employee_project (emp_id, project_id, hours_worked)
VALUES
(101, 201, 20),
(102, 202, 40),
(102, 207, 15),
(103, 202, 30),
(104, 203, 35),
(105, 203, 20),
(106, 204, 25),
(107, 204, 30),
(109, 202, 45),
(110, 205, 20),
(111, 203, 25);


-- **Q1.**
-- The HR department wants to display all employees with their respective department names.
select emp_id,emp_name,dept_name 
FROM employee e 
inner JOIN  department d 
on e.dept_id = d.dept_id order by dept_name;

---<<<One thing to remember: INNER JOIN excludes employees who don't have a matching department.
---your data, Tara (emp_id 113) will not appear because her dept_id is NULL.>>>


-- **Q2.**
-- The IT department wants to see its employees.
-- Display employee ID, employee name, salary, and department name for employees working in IT.
select emp_id ,emp_name,salary,dept_name
FROM employee e 
inner JOIN department d 
on e.dept_id = d.dept_id
WHERE dept_name = 'IT';

-- **Q3.**
-- The company wants to find employees earning more than 50000
-- Display employee name, salary, and department name.
SELECT emp_name,salary,dept_name
FROM employee e
JOIN
    department d
on e.dept_id = d.dept_id
WHERE salary>50000;


-- **Q4.**
-- The management wants to display all projects along with their department names and budgets.
SELECT project_id, project_name, dept_name, budget
from project p 
inner JOIN department d 
on p.dept_id = d.dept_id; 

-- **Q5.**
-- Display employees who work in the Finance or Sales department.
SELECT * FROM employee e
INNER join (select * from department WHERE dept_name in ('Sales','finance')) d     
on e.dept_id = d.dept_id

SELECT *
FROM employee e
INNER JOIN department d
ON e.dept_id = d.dept_id
WHERE dept_name IN ('Sales', 'Finance');
-- ---

-- ## PART B: LEFT JOIN AND RIGHT JOIN
-- **Q6.**
-- The HR department wants a complete employee list, including employees who are not assigned to any department.
SELECT * FROM employee e
LEFT join department d     
on e.dept_id = d.dept_id;


-- **Q7.**
-- Find employees who do not belong to any department.
SELECT * FROM employee e
LEFT join department d     
on e.dept_id = d.dept_id
WHERE dept_name is NULL;

-- **Q8.**
-- The management wants to see all departments with their employees, including departments that have no employees.
SELECT * from department d
left JOIN employee e 
on d.dept_id = e.dept_id;

-- **Q9.**
-- Find the departments that currently have no employees.
SELECT emp_name,dept_name FROM employee e
RIGHT JOIN
department d 
on d.dept_id = e.dept_id WHERE emp_name is NULL;
-- **Q10.**
-- The company wants to display all departments and their projects, including departments that have no projects.
SELECT d.dept_id, d.dept_name, p.project_id, p.project_name
FROM department d
LEFT JOIN project p
ON p.dept_id = d.dept_id;




-- ## PART C: FULL OUTER JOIN

-- MySQL does not directly support FULL OUTER JOIN.

-- **Q11.**

-- The management wants a complete report of all employees and departments.
-- Display all employees and all departments, including unmatched records.
-- Use LEFT JOIN, RIGHT JOIN, and UNION.
select e.emp_id,e.emp_name ,d.dept_id,d.dept_name 
FROM employee e
left JOIN
department d 
on e.dept_id = d.dept_id

UNION

select e.emp_id,e.emp_name ,d.dept_id,d.dept_name 
FROM employee e
right JOIN
department d 
on e.dept_id = d.dept_id;

-- **Q12.**

-- Find employees without departments and departments without employees in a single result.

-- Use FULL OUTER JOIN simulation.
select e.emp_id,e.emp_name ,d.dept_id,d.dept_name 
FROM employee e
LEFT JOIN
department d
on e.dept_id = d.dept_id

UNION

select e.emp_id,e.emp_name ,d.dept_id,d.dept_name 
FROM employee e
RIGHT JOIN
department d
on e.dept_id = d.dept_id;
-- ---

-- ## PART D: SELF JOIN

-- **Q13.**
-- The company wants to display each employee's name along with their manager's name.
select e.emp_name as employeename,m.emp_name as managername 
from employee e
LEFT JOIN employee m  
ON e.manager_id = m.emp_id;


-- Use SELF JOIN.

-- **Q14.**
-- Find employees who do not have any manager.
select e.emp_name as employeename,m.emp_name as managername 
from employee e
LEFT JOIN employee m  
ON e.manager_id = m.emp_id
WHERE e.manager_id is NULL;

-- **Q15.**
-- The management wants to find employees whose salary is greater than 
--their manager's salary.
-- Display employee name, employee salary, manager name, and manager salary.
select e.emp_name as employeename,e.salary,m.emp_name as managername,m.salary 
from employee e
LEFT JOIN employee m
ON e.manager_id = m.emp_id
WHERE e.salary> m.salary;
-- Neha	65000.00	Amit	60000.00
-- Vijay	75000.00	Rahul	50000.00
-- Meena	68000.00	Neha	65000.00
-- **Q16.**
-- Find employees who report to the same manager.
-- Display both employee names and their manager's name.
SELECT e.emp_name as employeename,m.emp_name as managername
from employee e
LEFT JOIN employee m
ON e.manager_id = m.emp_id
order by m.manager_id;

SELECT
    e1.emp_name AS employee1,
    e2.emp_name AS employee2,
    m.emp_name AS manager_name
FROM employee e1
JOIN employee e2
    ON e1.manager_id = e2.manager_id
    AND e1.emp_id < e2.emp_id
JOIN employee m
    ON e1.manager_id = m.emp_id;
-- ---

-- ## PART E: MULTIPLE TABLE JOINS
-- **Q17.**
-- The project manager wants a report containing employee names, project names, and working hours.
-- Use the employee, employee_project, and project tables.
SELECT
    e.emp_name,
    p.project_name,
    ep.hours_worked
FROM employee e
INNER JOIN employee_project ep
    ON e.emp_id = ep.emp_id
INNER JOIN project p
    ON ep.project_id = p.project_id;

-- **Q18.**

-- Display project names along with their department names and budgets.
SELECT
    p.project_name,
    d.dept_name,
    p.budget
FROM project p
INNER JOIN department d
    ON p.dept_id = d.dept_id;
-- **Q19.**

-- The company wants a complete employee project report.

-- Display employee name, department name, project name, and working hours.
SELECT
    e.emp_name,
    d.dept_name,
    p.project_name,
    ep.hours_worked
FROM employee e
LEFT JOIN department d
    ON e.dept_id = d.dept_id
LEFT JOIN employee_project ep
    ON e.emp_id = ep.emp_id
LEFT JOIN project p
    ON ep.project_id = p.project_id;
-- **Q20.**

-- Find employees working on projects having a budget greater than 300000.

-- Display employee name, project name, and project budget.
SELECT
    e.emp_name,
    p.project_name,
    p.budget
FROM employee e
INNER JOIN employee_project ep
    ON e.emp_id = ep.emp_id
INNER JOIN project p
    ON ep.project_id = p.project_id
WHERE p.budget > 300000;
-- ---

## PART F: JOIN WITH GROUP BY AND HAVING

-- **Q21.**

-- Find the total number of employees in each department, including departments having zero employees.
SELECT
    d.dept_name,
    COUNT(e.emp_id) AS total_employees
FROM department d
LEFT JOIN employee e
    ON d.dept_id = e.dept_id
GROUP BY d.dept_id, d.dept_name;
-- **Q22.**

-- Find the average salary of employees in each department.
-- Display department name and average salary.
SELECT e.dept_id,d.dept_name ,avg(salary) 
from employee e
join department d 
on e.dept_id = d.dept_id
GROUP BY dept_id;

-- **Q23.**
-- Find the total number of employees working on each project, including projects having zero employees.
select count(*),project

-- **Q24.**

-- The management wants to know the total working hours of each project.
-- Display project name and total working hours.

-- **Q25.**

-- Find departments having more than two employees.

-- Display department name and employee count.

-- ---

-- ## PART G: ADVANCED JOIN QUESTIONS

-- **Q26.**

-- Find employees who are working on more than one project.

-- Display employee name and total project count.

-- **Q27.**

-- Find employees who are not assigned to any project but belong to a department.

-- **Q28. CROSS JOIN**

-- The company wants to generate all possible employee and project combinations, whether an employee is actually working on that project or not.

-- Write a query using CROSS JOIN.

-- **Q29.**

-- Find the highest-paid employee in each department.

-- Display employee name, department name, and salary.

-- **Q30.**

-- The management wants to generate a complete department report containing:

-- 1. Department Name
-- 2. Total Employees
-- 3. Total Projects
-- 4. Total Project Budget
-- 5. Total Working Hours

-- Include all departments, even if they have no employees or projects.

-- Make sure that duplicate rows created by multiple JOINs do not affect the aggregate results.


-- **END OF ASSIGNMENT**