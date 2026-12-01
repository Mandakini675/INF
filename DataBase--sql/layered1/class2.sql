CREATE DATABASE student_layered;
use student_layered;
CREATE Table student_arch(
    rollno int PRIMARY KEY,
    name VARCHAR(30),
    age int,
    marks int
) ;

INSERT INTO student_arch (rollno, name, age, marks)
VALUES
(1, 'Amit', 20, 85),
(2, 'Priya', 19, 92),
(3, 'Rahul', 21, 76),
(4, 'Neha', 20, 88),
(5, 'Karan', 19, 65);