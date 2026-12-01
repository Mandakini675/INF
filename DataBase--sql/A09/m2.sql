create database  hospital;
-- QNO 2: Hospital - Doctors and Patients Management


-- 1. Create Doctors Table

CREATE TABLE if NOT EXISTS doctors(
    doctor_id int PRIMARY KEY AUTO_INCREMENT,
    doctor_name VARCHAR(50) not null ,
    specialization varchar(30) UNIQUE NOT NULL
);

-- 2. Create Patients Table

create Table if NOT exists patients(
    patient_id int PRIMARY KEY AUTO_INCREMENT,
    patient_name VARCHAR(40) NOT NULL,
    doctor_id INT NOT NULL,
    
    CONSTRAINT fk_doctor_patient 
    FOREIGN KEY (doctor_id)
    REFERENCES doctors(doctor_id)
    ON DELETE CASCADE
);



-- 3. Insert Sample Doctors

INSERT IGNORE INTO doctors(doctor_name,specialization)
VALUES
('Dr. Rajesh Sharma', 'Cardiology'),
('Dr. Priya Verma', 'Neurology'),
('Dr. Amit Patel', 'Orthopedics');


-- 4. Insert Sample Patients


INSERT IGNORE INTO patients(patient_name,doctor_id)
VALUES
('Rahul Mehta',1),
('Sneha jain',1),
('Aarav gupta',2),
('Ananya Singh', 2),
('Karan Malhotra', 3);

-- 5. Display All Doctors

select * from doctors;

-- 6. Display All Patients

select * FROM patients;

UPDATE patients
SET doctor_id=3
WHERE patient_id=3;


-- 8. Verify Updated Patient Record

SELECT * FROM patients
WHERE doctor_id=3;


-- 9. Delete a Doctor and Observe ON DELETE CASCADE
DELETE FROM doctors
WHERE doctor_id=2;



-- 10. Verify Remaining Doctors

SELECT * FROM doctorS;


-- 11. Verify Remaining Patients

SELECT * FROM patients;
