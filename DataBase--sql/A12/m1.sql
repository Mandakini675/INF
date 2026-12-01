-- Active: 1794506744958@@127.0.0.1@3306@employee_management3
show DATABASES;

create DATABASE employee_management3;
use employee_management3;

create table department(
    dept_if int ,
    dept_name VARCHAR(30),
    location VARCHAR(30)
);

alter Table department rename column dept_if to dept_id;

ALTER TABLE department
ADD PRIMARY KEY (dept_id);
INSERT INTO department VALUES(1,'HR','iNDORE'),
(2, 'IT', 'Pune'),
(3, 'Finance', 'Mumbai'),
(4, 'Sales', 'Indore'),
(5, 'Admin', 'Delhi'),
(6, 'Research', 'Bangalore');

CREATE TABLE EMPLOYEE(
    emp_id int ,
    emp_name VARCHAR(30),
    salary decimal(10,2),
    dept_id int,
    Foreign Key (dept_id) REFERENCES department(dept_id)
);

INSERT into employee 
VALUES
(101, 'Amit', 30000, 1),
(102, 'Rahul', 50000, 2),
(103, 'Priya', 40000, 2),
(104, 'Neha', 60000, 3),
(105, 'Rohit', 35000, 3),
(106, 'Sneha', 45000, 4),
(107, 'Karan', 55000, 4),
(108, 'Pooja', 28000, 1),
(109, 'Vijay', 70000, 2),
(110, 'Ankit', 32000, 5),
(111, 'Meena', 65000, 3),
(112, 'Arjun', 25000, 5);



-- Q1.
-- Display all employees whose salary is greater than the average
-- salary of all employees.
select emp_name,salary from employee
where salary >(select avg(salary) from employee);


-- Display the employee or employees who receive the highest salary
-- in the company.
select emp_name,salary,dept_id from employee
where salary = (select max(salary) from employee);



-- Q3.
-- Display the employee or employees who receive the lowest salary
-- in the company

select emp_name,salary,dept_id from employee
where salary = (select min(salary) from employee);



-- Q4.
-- Display all employees whose salary is greater than the salary
-- of Amit.
select emp_name from employee Where salary>(select salary from employee where emp_name = 'Amit');

-- Q5.
-- Display all employees whose salary is less than the salary
-- of Rahul.
select emp_name ,salary from employee where salary <
(select salary from employee where emp_name ='Rahul');

-- Q6.
-- Display employees who work in departments located in Indore.
-- Expected columns:
-- emp_id
-- emp_name
-- salary
-- dept_id
SELECT e.emp_id, e.emp_name, e.salary, e.dept_id
FROM employee AS e
INNER JOIN department AS d
ON e.dept_id = d.dept_id
WHERE d.location = 'Indore';




-- Q7.
-- Display employees who work in the IT or Finance departments.

-- Do not directly specify department IDs such as 2,3.
-- Obtain the department IDs using a subquery.

select * from employee 
where dept_id in  (
select dept_id from department where dept_id in ('it','finance'));


-- Q8.
-- Display employees who do not work in departments located in
-- Indore.
select * from employee
where dept_id not in 
(select dept_id from department where location = 'indore');


-- Q9.
-- Display departments that currently have no employees.
select * from department 
where count(dept_id)<
(select count(dept_id) from department);
-- Q10.
-- Display employees whose salary is greater than the average salary
-- of the IT department.SELECT *
SELECT * FROM employee
WHERE salary > (
    SELECT AVG(e.salary)
    FROM employee e
    JOIN department d
        ON e.dept_id = d.dept_id
    WHERE d.dept_name = 'IT'
);

-- Q11.
-- Display employees whose salary is greater than the average salary
-- of the Finance department.
select * FROM Employee
where salary>(select avg(e.salary) 
    FROM employee e join department d
    on e.dept_id = d.dept_id
    WHERE d.dept_name = 'Finance');

-- Q12.
-- Display employees whose salary is equal to the highest salary
-- in the IT department.
select * from employee
where salary = (
    SELECT MAX(e.salary) from employee e join department d 
    on e.dept_id = d.dept_id 
    where dept_name = 'IT'
);
-- Q13.
-- Display employees whose salary is less than the lowest salary
-- in the Sales department.
SELECT * from employee
WHERE SALARY < (SELECT min(e.salary)
    FROM employee e join department d 
    on e.dept_id = d.dept_id
    WHERE dept_name = 'Sales'
);

-- Q14.
-- Display employees whose salary is greater than at least one
-- employee working in the HR department.
SELECT * FROM employee
WHERE salary >(select e.salary
    FROM employee e join department d 
    on e.dept_id = d.dept_id
    WHERE d.dept_name = 'HR' order by e.salary asc limit 1
    );
-- using any
SELECT *
FROM employee
WHERE salary > ANY (
    SELECT e.salary
    FROM employee e
    JOIN department d
        ON e.dept_id = d.dept_id
    WHERE d.dept_name = 'HR'
);

-- Q15.
-- Display employees whose salary is greater than every employee
-- working in the HR department.
SELECT * FROM employee 
where salary> All(SELECT e.salary
    FROM employee e
    JOIN department d
        ON e.dept_id = d.dept_id
    WHERE d.dept_name = 'HR'
);

-- Q16.
-- Display employees whose salary is less than at least one
-- employee working in the IT department.
SELECT * FROM employee
WHERE salary < ANY(
    select e.salAry 
    FROM employee e
    JOIN department d
        ON e.dept_id = d.dept_id
    WHERE d.dept_name = 'IT'
);

-- Q17.
-- Display employees whose salary is greater than every employee
-- working in the Finance department.
SELECT * FROM employee    
WHERE SALARY > ALL(
    select e.salary from employee e join department d 
    on e.dept_id = d.dept_id
    WHERE d.dept_name = 'Finance'
);

-- Q18.
-- Display employees whose salary is below the salary of every
-- employee working in the IT department.
SELECT * FROM employee    
WHERE SALARY < ALL(
    select e.salary from employee e join department d 
    on e.dept_id = d.dept_id
    WHERE d.dept_name = 'IT'
);
SELECT * FROM EMPLOYEE;

-- Q19.
-- Display employees whose salary is greater than their own
-- department's average salary.
SELECT * FROM employee e
WHERE salary >(select AVG(e.salary)
    from employee e2 
    WHERE e.dept_id = e2.dept_id
    );
-- Take an employee.
-- Find that employee's department.
-- Calculate the average salary of that department.
-- Check whether the employee earns more than that average.
-- Repeat for the other employees.



-- Q20.
-- Display employees whose salary is less than their own
-- department's average salary.

select * from employee e 
where salary <(select avg(salary)
    From employee e2
    WHERE e.dept_id = e2.dept_id
);
    -- Q21.
-- Display employees whose salary is exactly equal to their own
-- department's average salary.

select * from employee e 
where salary = (select avg(salary)
    From employee e2
    WHERE e.dept_id = e2.dept_id
);

-- Q22.
-- Display the employee or employees who receive the highest salary
-- in each department.

-- Expected columns:

-- emp_id
-- emp_name
-- salary
-- dept_id
SELECT *
FROM employee e
WHERE e.salary = (
    SELECT MAX(e2.salary)
    FROM employee e2
    WHERE e2.dept_id = e.dept_id
);
-- Q23.
-- Display the employee or employees who receive the lowest salary
-- in each department.
select * from employee e
where e.salary = (
    select min(e2.salary)
    from employee e2
    where e.dept_id = e2.dept_id
)

-- Q24.
-- Display employees who are not the highest-paid employees of
-- their respective departments.
SELECT * FROM employee e 
where e.salary !=(
    select max(e2.salary) from employee e2 
    where  e.dept_id = e2.dept_id

);

-- Q25.
-- Display employees who are not the lowest-paid employees of
-- their respective departments.
SELECT * FROM employee e 
WHERE e.salary <>(
    select min(e2.salary) from employee e2
    WHERE e.dept_id = e2.dept_id
);
use employee_management3;
-- Q26.
-- Display the second-highest salary in the company.
-- Do not use LIMIT.
SELECT MAX(salary)
FROM employee
WHERE salary < (
    SELECT MAX(salary)
    FROM employee
);
 

-- Q27.
-- Display the employee or employees having the second-highest
-- salary.
-- Do not use LIMIT.
SELECT * FROM employee 
WHERE salary < (
    SELECT MAX(salary)
    FROM employee
);


-- Q28.
-- Display the third-highest salary in the company.
-- Do not use LIMIT.
SELECT MAX(salary) FROM employee 
WHERE salary < (
    SELECT MAX(salary)
    FROM employee
    WHERE salary < (
        SELECT MAX(salary)
        FROM employee
));
-- Q29.
-- Display the employee or employees having the third-highest
-- salary.
SELECT *
FROM employee
WHERE salary = (
    SELECT DISTINCT salary
    FROM employee
    ORDER BY salary DESC
    LIMIT 1 OFFSET 2
);

-- Q30.
-- Display all departments for which at least one employee exists.
select distinct d.dept_id,dept_name 
from employee e join department d 
on e.dept_id = d.dept_id;

-- Q31.
-- Display all departments for which no employee exists.

select *
from employee e 
LEFT join department d 
on e.dept_id = d.dept_id
-- where e.dept_id is NULL;
-- - d.dept_id belongs to the department table and is not NULL.
-- - e.dept_id belongs to the employee table and is NULL for unmatched departments.
-- That's the key concept.

SELECT * FROM department;
SELECT emp_id, emp_name, dept_id
FROM employee;
-- Q32.
-- Display departments where at least one employee earns more
-- than 60000.

SELECT d.dept_id,d.dept_name FROM
department d right JOIN
employee e 
on e.dept_id = d.dept_id
WHERE e.salary>60000;

-- Q33.
-- Display departments where no employee earns more than 60000.
select *
from department
where dept_id not in (
    select dept_id
    from employee
    where salary>60000
);

-- Q34.
-- Display departments where at least one employee earns less
-- than 30000.
SELECT * 
FROM department d
where EXISTS(
    SELECT 1 
    FROM employee e
    where  e.dept_id = d.dept_id
    AND e.salary < 30000
);
select * from employee;

-- Q35.
-- Display departments where no employee earns less than 30000.
select dept_id ,dept_name 
FROM department d
where EXISTS(
    select dept_id 
    from employee e 
    where e.dept_id = d.dept_id
    and e.salary<30000);

-- Q36.
-- Display employees who belong to a department that exists in
-- the department table.
SELECT e.emp_id ,e.emp_name from employee e
where EXISTS(
    select d.dept_id from department d
    where d.dept_id = e.dept_id
);

-- Q37.
-- Display employees whose salary is greater than their own
-- department's average salary.

-- Use a correlated subquery.
SELECT * FROM employee e1
WHERE e1.salary>(
    SELECT avg(salary) 
    from employee e2
    WHERE e1.dept_id = e2.dept_id
    );
SELECT e.emp_name, e.salary, e.dept_id
FROM employee e
JOIN (
    SELECT dept_id, AVG(salary) AS avg_salary
    FROM employee
    GROUP BY dept_id
) a
ON e.dept_id = a.dept_id
WHERE e.salary > a.avg_salary;
-- Q38.
-- Display employees whose salary is the maximum salary of their
-- department.

-- Use a correlated subquery.
SELECT emp_id,emp_name,salary,dept_id
FROM employee e1
WHERE e1.salary = (
    SELECT max(salary) from employee e2
    WHERE e1.dept_id = e2.dept_id
);
SELECT emp_id, emp_name, salary, dept_id
FROM employee
WHERE salary IN (
    SELECT MAX(salary)
    FROM employee
    GROUP BY dept_id
);
-- Q39.
-- Display employees whose salary is the minimum salary of their
-- department.

-- Use a correlated subquery.
SELECT * FROM employee
WHERE salary in(
    SELECT min(salary)
    FROM employee
    GROUP BY dept_id
);

-- Q40.
-- Display each employee along with the average salary of his/her
-- department.

-- Expected columns:

-- emp_id
-- emp_name
-- salary
-- dept_id
-- department_average_salary
SELECT e.emp_id,
    e.emp_name,
    e.salary,
    e.dept_id, 
    d.department_average_salary
from employee e
LEFT JOIN(
    SELECT dept_id,avg(Salary) as department_average_salary
    FROM employee
    WHERE dept_id IS NOT NULL
    GROUP BY dept_id
) as d
on e.dept_id =d.dept_id;



-- Q41.
-- Display each employee along with the highest salary in his/her
-- department.

-- Expected columns:

-- emp_id
-- emp_name
-- salary
-- dept_id
-- department_highest_salary
SELECT e.emp_id,
    e.emp_name,
    e.salary,
    e.dept_id, 
    d.department_highest_salary
from employee e
LEFT JOIN(
    SELECT dept_id,max(salary) as department_highest_salary
    FROM employee
    GROUP BY dept_id
) as d
on e.dept_id = d.dept_id;

-- Q42.
-- Display each employee along with the lowest salary in his/her
-- department.

-- Expected columns:

-- emp_id
-- emp_name
-- salary
-- dept_id
-- department_lowest_salary

SELECT e.emp_id,
    e.emp_name,
    e.salary,
    e.dept_id, 
    d.department_lowest_salary
from employee e
LEFT JOIN(
    SELECT dept_id,min(salary) as department_lowest_salary
    FROM employee
    GROUP BY dept_id
) as d
on e.dept_id = d.dept_id;

-- Q43.
-- Display each employee along with the company's overall average
-- salary.

-- Expected columns:

-- emp_id
-- emp_name
-- salary
-- company_average_salary

SELECT e.emp_id,
    e.emp_name,
    e.salary,
    e.dept_id, 
    d.department_average_salary
from employee e
CROSS JOIN(
    SELECT avg(salary) as department_average_salary
    FROM employee
    
) as d;

-- Q44.
-- Display each employee along with the difference between his/her
-- salary and the company's average salary.
-- Expected columns:
-- emp_id
-- emp_name
-- salary
-- salary_difference
SELECT emp_id,emp_name,salary - (
    SELECT avg(salary) FROM employee
)as salary_difference
FROM employee;


-- Q45.
-- Display each employee along with the name of his/her department.
-- The department name must be obtained using a subquery.

-- Expected columns:

-- emp_id
-- emp_name
-- salary
-- dept_name
select 
    e.emp_id,
    e.emp_name,
    e.salary,
    (select d.dept_name from department d
        WHERE e.dept_id = d.dept_id
    ) as dept_name
FROM employee e;

-- Q46.
-- Display departments whose average salary is greater than the
-- average salary of the entire company.
SELECT
    d.dept_id,
    d.dept_name
FROM department d
JOIN employee e
    ON d.dept_id = e.dept_id
GROUP BY d.dept_id, d.dept_name
HAVING AVG(e.salary) > (
    SELECT AVG(salary)
    FROM employee
);
-- Q47.
-- Display departments whose average salary is less than the
-- average salary of the entire company.
SELECT
    d.dept_id,
    d.dept_name
FROM department d
JOIN employee e
    on d.dept_id = e.dept_id
GROUP BY d.dept_id, d.dept_name
HAVING  AVG(e.salary)<(
    SELECT AVG(salary) FROM employee
);

-- Q48.
-- Display the department having the highest average salary.
SELECT
    d.dept_id,
    d.dept_name
FROM department d
JOIN employee e
on d.dept_id = e.dept_id
GROUP BY d.dept_id, d.dept_name
HAVING (select max(salary) from employee);

-- Q49.
-- Display the department having the lowest average salary.
SELECT
    d.dept_id,
    d.dept_name,
    avg(e.salary) as average_salary
FROM department d
JOIN employee e
on d.dept_id = e.dept_id
GROUP BY d.dept_id,d.dept_name
ORDER BY average_salary ASC
LIMIT 1;

-- Q50.
-- Display employees who work in the department having the
-- highest average salary.
SELECT
    d.dept_id,
    d.dept_name,
    avg(e.salary) as average_salary
FROM department d
JOIN employee e
on d.dept_id = e.dept_id
GROUP BY d.dept_id,d.dept_name
ORDER BY average_salary DESC
LIMIT 1;

-- Q51.
-- Display employees who work in the department having the
-- lowest average salary.
SELECT
    e.emp_id,
    e.emp_name,
    d.dept_id,
    d.dept_name
FROM department d
JOIN employee e
    on d.dept_id = e.dept_id
WHERE e.dept_id = (
    SELECT dept_id
    FROM employee
    GROUP BY dept_id
    ORDER BY AVG(salary) ASC
    LIMIT 1
);

-- Q52.
-- Display departments having more employees than the average
-- number of employees per department.
select d.dept_id,
    d.dept_name,
    COUNT(e.emp_id) AS employee_count 
from department d
INNER JOIN employee e
on e.dept_id = d.dept_id
GROUP BY d.dept_id;
-- Q53.
-- Display departments where every employee earns more than 30000.
select d.dept_id,
    d.dept_name
from department d
INNER JOIN employee e
    ON d.dept_id = e.dept_id
GROUP BY d.dept_id
HAVING MIN(e.salary) > 30000;

-- Q54.
-- Display departments where at least one employee earns more
-- than 50000 and at least one employee earns less than 35000.
select d.dept_id,
    d.dept_name
from department d
WHERE EXISTS
        (SELECT 1 from employee e
        WHERE e.dept_id=d.dept_id
        and e.salary>50000)
    and 
    EXISTS(
        SELECT 1 from employee e
        WHERE e.dept_id=d.dept_id
        and e.salary<35000);

-- Q55.
-- Display departments where every employee earns less than 70000.
SELECT
    d.dept_id,
    d.dept_name
FROM department d
JOIN employee e
    ON d.dept_id = e.dept_id
GROUP BY d.dept_id, d.dept_name
HAVING MAX(e.salary) < 70000;
-- Q56.
-- Display employees whose salary is greater than the average of
-- all department average salaries.
SELECT
    e.emp_id,
    e.emp_name,
    e.salary
FROM employee e
WHERE e.salary > (
    SELECT AVG(temp.average)
    FROM (
        SELECT AVG(salary) AS average
        FROM employee
        GROUP BY dept_id
    ) AS temp
);

-- START
-- 1. Take the employee table.
-- 2. Calculate the average salary of each department.
--    GROUP BY department ID.
-- 3. Store those department averages in a temporary result.
-- 4. Calculate the average of all the department averages.
-- 5. Go through each employee.
-- 6. Compare the employee's salary with the calculated average.
-- 7. If employee salary > average of department averages:
-- Display employee ID, name and salary.
-- END


-- Q57.
-- Display the department whose maximum employee salary is the
-- highest among all departments.

SELECT
    d.dept_id,
    d.dept_name
FROM department d
WHERE d.dept_id = (
    SELECT dept_id
    FROM employee
    ORDER BY salary DESC
    LIMIT 1
);
show tables;
SELECT DATABASE();
SELECT * FROM department;

-- Q58.
-- Display the department whose minimum employee salary is the
-- lowest among all departments.
SELECT
    d.dept_id,
    d.dept_name
FROM department d
WHERE d.dept_id = (
    SELECT dept_id
    FROM employee
    ORDER BY salary 
    LIMIT 1
);

-- Q59.
-- Display employees whose salary is greater than the maximum
-- salary of the HR department.
SELECT
    e.emp_id,
    e.emp_name,
    e.salary
from employee e
WHERE e.salary>(
    SELECT MAX(e2.salary)
    FROM employee e2
    JOIN department d
        ON e2.dept_id = d.dept_id
    WHERE d.dept_name = 'HR'
);   

-- Q60.
-- Display employees whose salary is less than the minimum salary
-- of the Finance department.
SELECT
    e.emp_id,
    e.emp_name,
    e.salary
from employee e
WHERE e.salary<(
    select min(e2.salary)
    FROM employee e2
    join department d
      on d.dept_id = e2.dept_id
    WHERE dept_name='Finance'
);

-- Q61.
-- Display employees whose salary is greater than every employee
-- in HR but less than the salary of at least one employee in IT.
SELECT
    e.emp_id,
    e.emp_name,
    e.salary
from employee e
WHERE e.salary>(
    SELECT MAX(e2.salary)
    FROM employee e2
    JOIN department d
        ON e2.dept_id = d.dept_id
    WHERE d.dept_name = 'HR'
)
and 
   e.salary<(
    select max(e2.salary)
    FROM employee e2
    join department d
      on d.dept_id = e2.dept_id
    WHERE dept_name='it' 
);

-- rules:------------------------------------------->>>>>>>>>>>>>>>>>>>>>>>>>>>>>
-- Compare all four rules
-- Using IT salaries: 42,000, 50,000, 75,000.
-- Question wording	Comparison	Value to use
-- Greater than every employee	Salary > every IT salary	MAX() = 75,000
-- Less than every employee	Salary < every IT salary	MIN() = 42,000
-- Greater than at least one	Salary > at least one IT salary	MIN() = 42,000
-- Less than at least one	Salary < at least one IT salary	MAX() = 75,000

-- The easiest way to remember:
-- - Every → compare against the extreme that makes the condition hardest to satisfy.
-- - At least one → compare against the extreme that makes the condition easiest to satisfy.
-- Q62.
-- Display employees whose salary is greater than at least one
-- employee in Finance but less than every employee in IT.
SELECT 
    e.emp_id,
    e.emp_name,
    e.salary
from employee e

WHERE e.salary>(
    SELECT min(salary) FROM employee e2
    join department d
    on e2.dept_id = d.dept_id
    WHERE d.dept_name = 'fINANCE'
)
AND 
   e.salary< ALL(SELECT e2.salary
   from employee e2
   join department d
   on e2.dept_id = d.dept_id
   WHERE d.dept_name = 'IT'
   );

-- Q63.
-- Display employees who work in departments where the department's
-- average salary is greater than 40000.
SELECT 
    e.emp_id,
    e.emp_name,
    e.salary
from employee e
WHERE e.dept_id IN(
    select dept_id
    from employee 
    GROUP BY dept_id 
    having avg(salary)>40000 )
;
-- Q64.
-- Display departments where the average salary is greater than
-- 40000 and at least one employee earns more than 60000.
SELECT
    d.dept_id,
    d.dept_name
FROM department d
WHERE d.dept_id IN(
    select dept_id
    from employee 
    GROUP BY dept_id 
    having avg(salary)>40000 )
AND
    d.dept_id IN(
    select dept_id
    from employee 
    WHERE salary>60000
    );

-- Q65.
-- Display employees whose salary is greater than their department
-- average salary but less than the company's overall average salary.
SELECT 
    e.emp_id,
    e.emp_name,
    e.salary
FROM employee e
WHERE e.salary>(
    select avg(salary) 
    from employee e2
    WHERE e2.dept_id = e.dept_id
)
AND
    e.salary < (
    SELECT AVG(salary)
    FROM employee
);
-- Q66.
-- Display employees whose salary is less than their department
-- average salary but greater than the company's overall average
-- salary.
select 
    e.emp_id,
    e.emp_name,
    e.salary
FROM employee e
WHERE e.salary<(
    SELECT avg(e2.salary) FROM employee e2
    WHERE e.dept_id = e2.dept_id
)
AND
    e.salary > (
        SELECT avg(salary)
        FROM employee
    );

-- Q67.
-- Display the highest-paid employee from each department without
-- using GROUP BY to directly select the employee.
select 
    e.emp_id,
    e.emp_name,
    e.salary
FROM employee e
WHERE e.salary = (
        SELECT max(e2.salary) from employee e2
        WHERE e.dept_id = e2.dept_id
        
    );

-- Q68.
-- Display the second-highest salary employee from each department.

SELECT
    e.emp_id,
    e.emp_name,
    e.salary,
    e.dept_id
FROM employee e
WHERE e.salary = (
    SELECT salary
    FROM employee e2
    WHERE e2.dept_id = e.dept_id
    ORDER BY salary DESC
    LIMIT 1 OFFSET 1
);
-- Q69.
-- Display departments that have at least two employees.
select d.dept_id,
    d.dept_name
FROM department d
WHERE d.dept_id IN(
    select e.dept_id from employee e         
    GROUP BY e.dept_id
    HAVING count(*)>=3
);

-- Q70.
-- Display employees working in departments that have more employees
-- than the HR department.
SELECT
    e.emp_id,
    e.emp_name,
    e.salary
FROM employee e
WHERE e.dept_id IN (
    SELECT dept_id
    FROM employee
    GROUP BY dept_id
    HAVING COUNT(*) > (
        SELECT COUNT(*)
        FROM employee e2
        JOIN department d
            ON e2.dept_id = d.dept_id
        WHERE d.dept_name = 'HR'
    )
);

-- Q71.
-- Display employees working in departments that have fewer employees
-- than the IT department.
SELECT
    e.emp_id,
    e.emp_name,
    e.salary
FROM employee e 
WHERE e.dept_id IN(
    SELECT dept_id
    FROM employee
    GROUP BY dept_id
    HAVING count(*)<
        (select COUNT(*) 
        FROM employee e2
        JOIN department d ON e2.dept_id = d.dept_id
        WHERE d.dept_name = 'IT')
);

-- Q72.
-- Display the department(s) having the same average salary as the
-- Finance department.
SELECT dept_id
FROM employee
GROUP BY dept_id
HAVING avg(salary) = (
    SELECT avg(salary)
    FROM employee e
    JOIN department d
    on e.dept_id = d.dept_id
    WHERE dept_name='Finance'
);

-- Q73.
-- Display employees whose salary is equal to the highest salary
-- of any department other than their own department.
SELECT
    e.emp_id,
    e.emp_name,
    e.salary
from employee e
WHERE e.salary = ANY (
    SELECT MAX(e2.salary)
    FROM employee e2
    WHERE e2.dept_id <> e.dept_id
    GROUP BY e2.dept_id
);
-- Q74.
-- Display employees whose salary is greater than the average salary
-- of every department.
SELECT
    e.emp_id,
    e.emp_name,
    e.salary
from employee e
WHERE e.salary>ALL(
    SELECT AVG(salary)
    FROM employee
    GROUP BY dept_id
    );

-- Q75.
-- Display employees whose salary is greater than the average salary
-- of at least one department.
SELECT
    e.emp_id,
    e.emp_name,
    e.salary
from employee e
WHERE e.salary>ANY(
    SELECT AVG(salary)
    FROM employee
    WHERE dept_id IS NOT NULL
    GROUP BY dept_id
    );

-- Q76.😭
-- Display the employee whose salary is closest to the company's
-- average salary.
SELECT
    e.emp_id,
    e.emp_name,
    e.salary
FROM employee e
ORDER BY ABS( e.salary - (
    SELECT AVG(salary)
    FROM employee)
    )
LIMIT 1;


-- Q77.
-- Display the department whose average salary is closest to the
-- company's overall average salary.
SELECT
    dept_id,dept_name
FROM department d
WHERE dept_id =(
    SELECT
    e.dept_id
    FROM employee e
    GROUP BY e.dept_id
    ORDER BY ABS( 
        avg(e.salary) - (
        SELECT AVG(salary)
        FROM employee)
    )
    LIMIT 1
);



-- Q78.
-- Display employees who are earning more than the average salary
-- of all employees but are not the highest-paid employee.
SELECT
    e.emp_id,
    e.emp_name,
    e.salary
FROM employee e
WHERE e.salary > (
    SELECT AVG(salary) FROM employee
) AND 
e.salary<>(
    SELECT max(salary) FROM employee
);

-- Q79.
-- Display employees who earn more than the average salary of their
-- department and whose department has at least two employees.
SELECT
    e.emp_id,
    e.emp_name,
    e.salary
FROM employee e
WHERE e.salary >(
    SELECT AVG(e2.salary)
    FROM employee e2
    WHERE e2.dept_id = e.dept_id
)
AND e.dept_id IN (
    SELECT dept_id
    FROM employee
    GROUP BY dept_id
    HAVING COUNT(*) >= 2
);


-- Q80.
-- Find employees who satisfy ALL of the following conditions:

-- 1. Salary is greater than the company average salary.
-- 2. Salary is greater than their department average salary.
-- 3. Their department has at least two employees.
-- 4. They are not the highest-paid employee in the company.

SELECT
    e.emp_id,
    e.emp_name,
    e.salary
FROM employee e
WHERE e.salary > (
    SELECT AVG(salary) FROM employee
) AND 
e.salary >(
    SELECT AVG(e2.salary)
    FROM employee e2
    WHERE e2.dept_id = e.dept_id
)AND
e.dept_id IN (
    SELECT dept_id
    FROM employee
    GROUP BY dept_id
    HAVING COUNT(*) >= 2
)AND
e.salary<>(
    SELECT max(salary) FROM employee
);



-- ============================================================
-- CHALLENGE QUESTIONS
-- ============================================================


-- Q81.
-- Find the department having the second-highest average salary.
SELECT d.dept_id,AVG(e.salary) as avgsalary
from department d 
JOIN employee e
    on d.dept_id = e.dept_id
GROUP BY e.dept_id
ORDER BY avgsalary DESC LIMIT 1,1;
-- Q82.
-- Find the employee working in the department having the
-- second-highest average salary.
SELECT 
    e.emp_id,
    e.emp_name,
    e.salary
FROM employee e
WHERE e.dept_id IN (
    SELECT dept_id
    FROM (
        SELECT d.dept_id
        FROM department d
        JOIN employee e2
            ON d.dept_id = e2.dept_id
        GROUP BY d.dept_id
        ORDER BY AVG(e2.salary) DESC
        LIMIT 1 OFFSET 1
    ) AS second_dept
);

-- Q83.
-- Find the second-highest salary employee from every department.
SELECT 
    e.emp_id,
    e.emp_name,
    e.salary
FROM employee e
WHERE e.dept_id IN (
    SELECT dept_id
    FROM (
        SELECT d.dept_id
        FROM department d
        JOIN employee e2
            ON d.dept_id = e2.dept_id
        GROUP BY d.dept_id
        ORDER BY max(e2.salary) DESC
        LIMIT 1 OFFSET 1
    ) AS second_dept
);

-- Q84.
-- Find the department having the second-highest maximum salary.
SELECT dept_id,dept_name
FROM department d 
JOIN (
    SELECT dept_id, MAX(salary) AS max_salary
    FROM employee
    GROUP BY dept_id
    ORDER BY max_salary DESC
    LIMIT 1 OFFSET 1
) AS second_dept
ON d.dept_id = second_dept.dept_id;

-- Q85.
-- Find employees whose salary is greater than the average salary
-- of the department having the second-highest average salary.
SELECT
    e.emp_id,
    e.emp_name,
    e.salary
FROM employee e
WHERE e.salary >(select avg(salary) as avgsalary
    from employee e2 
    GROUP BY e2.dept_id 
    ORDER BY avgsalary 
    DESC limit 1 OFFSET 1
 );

-- Q86.
-- Find the employee(s) whose salary is closest to the highest
-- salary in the company without being the highest-paid employee.
SELECT 
    e.emp_id,
    e.emp_name,
    e.salary
FROM employee e
WHERE ABS(salary - (SELECT MAX(salary) FROM employee));
    

-- Q77.
-- Display the department whose average salary is closest to the
-- company's overall average salary.
SELECT
    dept_id,dept_name
FROM department d
WHERE dept_id =(
    SELECT
    e.dept_id
    FROM employee e
    GROUP BY e.dept_id
    ORDER BY ABS( 
        avg(e.salary) - (
        SELECT AVG(salary)
        FROM employee)
    )
    LIMIT 1
);
-- Q87.
-- Find departments where the difference between the highest and
-- lowest salary is greater than 30000.


-- Q88.
-- Find employees whose salary is above their department average
-- and whose salary difference from the department average is
-- greater than 10000.


-- Q89.
-- Find the department(s) where the highest-paid employee earns
-- more than the highest-paid employee of the HR department.


-- Q90.
-- Find employees who earn more than every employee in HR,
-- Finance, and Sales.


-- ============================================================
-- FINAL INTERVIEW CHALLENGE
-- ============================================================


-- Q91.
-- Without using:

-- JOIN
-- LIMIT
-- WINDOW FUNCTIONS

-- Find the employee having the third-highest distinct salary.


-- Q92.
-- Without using LIMIT or Window Functions, find the employee
-- having the second-highest salary in each department.


-- Q93.
-- Find the department(s) in which every employee earns more than
-- the company's average salary.


-- Q94.
-- Find the department(s) in which at least one employee earns more
-- than the company's average salary and at least one employee earns
-- less than the company's average salary.


-- Q95.
-- Find employees whose salary satisfies all the following:

-- 1. Greater than their department average.
-- 2. Greater than the company average.
-- 3. Less than the highest salary in the company.


-- Q96.
-- Find the department having the highest average salary and then
-- display all employees belonging to that department along with
-- their salary.


-- Q97.
-- Find the department having the lowest average salary and then
-- display all employees belonging to that department.


-- Q98.
-- Find the department with the highest number of employees and
-- display all employees belonging to that department.


-- Q99.
-- Find the department with the lowest number of employees,
-- excluding departments having zero employees, and display its
-- employees.


-- Q100.
-- Find employees who satisfy ALL of the following conditions:

-- 1. Salary is above their department average.
-- 2. Salary is above the company average.
-- 3. Employee is not the highest-paid employee of the department.
-- 4. Employee works in a department having at least 2 employees.

-- Display:

-- emp_id
-- emp_name
-- salary
-- dept_id


-- ============================================================