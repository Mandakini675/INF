USE LIBRARY_MANAGEMENT;

-- Create a Students table:
-- StudentID (PRIMARY KEY, AUTO_INCREMENT)
-- StudentName (NOT NULL)

CREATE TABLE IF NOT EXISTS student1
(
    student_id int PRIMARY KEY AUTO_INCREMENT,
    student_name VARCHAR(30) NOT NULL

);


-- Create an Exams table:
-- ExamID (PRIMARY KEY, AUTO_INCREMENT)
-- SubjectName (NOT NULL, UNIQUE)

CREATE TABLE if NOT exists exam_table(
    exam_id int PRIMARY KEY AUTO_INCREMENT,
    subject_name varchar(50) NOT NULL UNIQUE
)

CREATE TABLE RESULTS(
    result_id int PRIMARY KEY AUTO_INCREMENT,
    student_id int NOT NULL,
    exam_id int NOT NULL,
    score int NOT NULL check(score BETWEEN 0 AND 100),

    CONSTRAINT fk_result_student FOREIGN KEY(student_id) REFERENCES student1(student_id),
    CONSTRAINT fk_result_exam FOREIGN KEY(exam_id) REFERENCES exam_table(exam_id)
    
)


INSERT IGNORE INTO student1(student_name)
VALUES ('Rahul Sharma'),
    ('Priya Verma'),
    ('Amit Patel');
INSERT IGNORE INTO exam_table (subject_name)
VALUES ('Database Management System'),
    ('Java Programming'),
    ('Computer Networks');
INSERT IGNORE INTO results (student_id, exam_id, score)
VALUES (1, 1, 85),
    (1, 2, 90),
    (2, 1, 78),
    (2, 3, 88),
    (3, 2, 92);

alter Table results DROP FOREIGN key fk_result_student,
        DROP FOREIGN key fk_result_exam;


ALTER TABLE results
add constraint fk_result_student foreign key (student_id) references student1(student_id) on DELETE CASCADE,
    add constraint fk_result_exam foreign key (exam_id) references exam_table(exam_id);

-- Delete a student and verify that their associated results are automatically deleted.

delete from student1
where student_id = 2;

-- Update an exam's subject name and observe the effect.

update exam_table
set subject_name="IoT"
where exam_id=1;