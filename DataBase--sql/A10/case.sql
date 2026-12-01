CASE STUDY: Hospital Management & Appointment System


============================================================
1. BUSINESS SCENARIO
============================================================

A private hospital wants to develop a MySQL database to manage its daily operations.

The hospital has departments, doctors, patients, appointments, prescriptions and
medicines.

A patient can visit the hospital multiple times. Every visit is recorded as an
appointment between a patient and a doctor.

Each doctor belongs to a department.

After an appointment, the doctor may create a prescription. A prescription can
contain multiple medicines.

The hospital also wants the database to maintain historical records wherever
required.

Your task is to analyze the business requirements and design the database.


============================================================
2. DEPARTMENT DATA
============================================================

department_id | department_name | floor_no
------------------------------------------------
101           | Cardiology       | 3
102           | Neurology        | 4
103           | Orthopedics      | 2
104           | Dermatology      | 1
create table department(department_id int primary key,department_name varchar(30) not null unique ,floor_no int not null unique );


 select * from department;
+---------------+-----------------+----------+
| department_id | department_name | floor_no |
+---------------+-----------------+----------+
|           101 | Cardiology      |        3 |
|           102 | Neurology       |        4 |
|           103 | Orthopedics     |        2 |
|           104 | Dermatology     |        1 |
+---------------+-----------------+----------+
4 rows in set (0.00 sec)


============================================================
3. DOCTOR DATA
============================================================

doctor_id | doctor_name      | specialization | department_id
----------------------------------------------------------------
201       | Dr. Rajesh Sharma| Cardiologist   | 101
202       | Dr. Neha Verma   | Neurologist    | 102
203       | Dr. Amit Jain    | Orthopedic     | 103
204       | Dr. Priya Singh  | Dermatologist  | 104
205       | Dr. Karan Mehta  | Cardiologist   | 101
create table doctor(doctor_id int primary key ,doctor_name varchar(30) not null unique,specialization varchar(30) not null ,department_id int ,foreign key (department_id) references department(department_id) on delete set null ON UPDATE CASCADE);
Query OK, 0 rows affected (0.07 sec)

 select * from doctor;
+-----------+-------------------+----------------+---------------+
| doctor_id | doctor_name       | specialization | department_id |
+-----------+-------------------+----------------+---------------+
|       201 | Dr. Rajesh Sharma | Cardiologist   |           101 |
|       202 | Dr. Neha Verma    | Neurologist    |           102 |
|       203 | Dr. Amit Jain     | Orthopedic     |           103 |
|       204 | Dr. Priya Singh   | Dermatologist  |           104 |
|       205 | Dr. Karan Mehta   | Cardiologist   |           101 |
+-----------+-------------------+----------------+---------------+
5 rows in set (0.00 sec)


============================================================
4. PATIENT DATA
============================================================

patient_id | patient_name  | gender | city
------------------------------------------------
301        | Rahul Verma   | Male   | Indore
302        | Sneha Sharma  | Female | Bhopal
303        | Amit Patel    | Male   | Indore
304        | Pooja Gupta   | Female | Ujjain
305        | Rohan Jain    | Male   | Dewas
306        | Neha Patel    | Female | Indore

create table PATIENT(patient_id int primary key, patient_name varchar(30) not null ,gender enum ("male","female","others") not null, city varchar(30) not null);
Query OK, 0 rows affected (0.03 sec)
 select * from PATIENT;
+------------+--------------+--------+--------+
| patient_id | patient_name | gender | city   |
+------------+--------------+--------+--------+
|        301 | Rahul Verma  | male   | Indore |
|        302 | Sneha Sharma | female | Bhopal |
|        303 | Amit Patel   | male   | Indore |
|        304 | Pooja Gupta  | female | Ujjain |
|        305 | Rohan Jain   | male   | Dewas  |
|        306 | Neha Patel   | female | Indore |
+------------+--------------+--------+--------+
6 rows in set (0.00 sec)


============================================================
5. MEDICINE DATA
============================================================

medicine_id | medicine_name | manufacturer       | price
----------------------------------------------------------
401         | Paracetamol   | ABC Pharma         | 30
402         | Azithromycin  | XYZ Pharma         | 120
403         | Pantoprazole  | MedLife            | 80
404         | Amoxicillin   | HealthCare Pharma  | 150
405         | Ibuprofen     | ABC Pharma         | 60
406         | Cetirizine    | MedLife            | 45

create table MEDICINE(medicine_id int primary key ,medicine_name varchar(30) not null unique,manufacturer varchar(40) not null , price decimal (10,2) not null);
Query OK, 0 rows affected (0.07 sec)
 SELECT * FROM MEDICINE;
+-------------+---------------+-------------------+--------+
| medicine_id | medicine_name | manufacturer      | price  |
+-------------+---------------+-------------------+--------+
|         401 | Paracetamol   | ABC Pharma        |  30.00 |
|         402 | Azithromycin  | XYZ Pharma        | 120.00 |
|         403 | Pantoprazole  | MedLife           |  80.00 |
|         404 | Amoxicillin   | HealthCare Pharma | 150.00 |
|         405 | Ibuprofen     | ABC Pharma        |  60.00 |
|         406 | Cetirizine    | MedLife           |  45.00 |
+-------------+---------------+-------------------+--------+
6 rows in set (0.00 sec)



============================================================
6. APPOINTMENT
============================================================

The hospital wants to maintain appointment information.

Each appointment belongs to:
- One patient
- One doctor
- One department

Therefore, the APPOINTMENT table will contain MULTIPLE FOREIGN KEYS.

Required columns:

appointment_id
appointment_date
appointment_time
patient_id
doctor_id
department_id
status


The following data must be inserted:

appointment_id | date       | time  | patient_id | doctor_id | department_id | status
---------------------------------------------------------------------------------------
501             | 2026-09-01 | 10:00 | 301        | 201       | 101           | Completed
502             | 2026-09-01 | 11:00 | 302        | 202       | 102           | Completed
503             | 2026-09-02 | 09:30 | 303        | 203       | 103           | Completed
504             | 2026-09-02 | 12:00 | 304        | 204       | 104           | Cancelled
505             | 2026-09-03 | 10:30 | 301        | 205       | 101           | Completed
506             | 2026-09-03 | 11:30 | 305        | 203       | 103           | Completed
507             | 2026-09-04 | 09:00 | 306        | 201       | 101           | Scheduled
508             | 2026-09-04 | 14:00 | 302        | 202       | 102           | Scheduled

create table APPOINTMENT(appointment_id int primary key ,appointment_date date not null,appointment_time time not null,patient_id int ,doctor_id int,department_id int ,status enum("Completed",'Scheduled','Cancelled'),foreign key (patient_id) references patient(patient_id) on delete cascade,foreign key (doctor_id) references doctor(doctor_id) on delete set null,foreign key(department_id) references department(department_id) on delete set null on update cascade);
Query OK, 0 rows affected (0.44 sec)

SELECT * FROM APPOINTMENT;
+----------------+------------------+------------------+------------+-----------+---------------+-----------+
| appointment_id | appointment_date | appointment_time | patient_id | doctor_id | department_id | status    |
+----------------+------------------+------------------+------------+-----------+---------------+-----------+
|            501 | 2026-09-01       | 10:00:00         |        301 |       201 |           101 | Completed |
|            502 | 2026-09-01       | 11:00:00         |        302 |       202 |           102 | Completed |
|            503 | 2026-09-02       | 09:30:00         |        303 |       203 |           103 | Completed |
|            504 | 2026-09-02       | 12:00:00         |        304 |       204 |           104 | Cancelled |
|            505 | 2026-09-03       | 10:30:00         |        301 |       205 |           101 | Completed |
|            506 | 2026-09-03       | 11:30:00         |        305 |       203 |           103 | Completed |
|            507 | 2026-09-04       | 09:00:00         |        306 |       201 |           101 | Scheduled |
|            508 | 2026-09-04       | 14:00:00         |        302 |       202 |           102 | Scheduled |
+----------------+------------------+------------------+------------+-----------+---------------+-----------+
8 rows in set (0.00 sec)


============================================================
7. PRESCRIPTION
============================================================

After an appointment, a doctor can create a prescription.

Each prescription belongs to:
- One appointment
- One patient
- One doctor

Required columns:

prescription_id
prescription_date
appointment_id
patient_id
doctor_id
remarks


Data:

prescription_id | date       | appointment_id | patient_id | doctor_id | remarks
--------------------------------------------------------------------------------
601             | 2026-09-01 | 501            | 301        | 201       | BP observation
602             | 2026-09-01 | 502            | 302        | 202       | Migraine treatment
603             | 2026-09-02 | 503            | 303        | 203       | Knee pain
604             | 2026-09-03 | 505            | 301        | 205       | Heart checkup
605             | 2026-09-03 | 506            | 305        | 203       | Back pain

create table PRESCRIPTION(prescription_id int primary key, PRESCRIPTION_date date not null,appointment_id int,patient_id int, doctor_id int,remarks varchar(30) not null,foreign key (appointment_id) references APPOINTMENT(APPOINTMENT_id) ON DELETE CASCADE,foreign key (patient_id) references patient(patient_id) , foreign key ( doctor_id) references  doctor(doctor_id) ON UPDATE SET NULL);
Query OK, 0 rows affected (0.08 sec)

SELECT * FROM PRESCRIPTION;
+-----------------+-------------------+----------------+------------+-----------+--------------------+
| prescription_id | PRESCRIPTION_date | appointment_id | patient_id | doctor_id | remarks            |
+-----------------+-------------------+----------------+------------+-----------+--------------------+
|             601 | 2026-09-01        |            501 |        301 |       201 | BP observation     |
|             602 | 2026-09-01        |            502 |        302 |       202 | Migraine treatment |
|             603 | 2026-09-02        |            503 |        303 |       203 | Knee pain          |
|             604 | 2026-09-03        |            505 |        301 |       205 | Heart checkup      |
|             605 | 2026-09-03        |            506 |        305 |       203 | Back pain          |
+-----------------+-------------------+----------------+------------+-----------+--------------------+
5 rows in set (0.00 sec)

============================================================
8. PRESCRIPTION_MEDICINE
============================================================

One prescription can contain multiple medicines.

One medicine can be used in multiple prescriptions.

Therefore, this is a MANY-TO-MANY relationship.

Create a bridge table:

prescription_medicine

Required columns:

prescription_id
medicine_id
dosage
duration_days
quantity

Use a COMPOSITE PRIMARY KEY:

PRIMARY KEY (prescription_id, medicine_id)


Data:

prescription_id | medicine_id | dosage | duration_days | quantity
-----------------------------------------------------------------
601             | 401         | 1-0-1  | 5             | 10
601             | 403         | 1-0-0  | 5             | 5
602             | 403         | 1-0-0  | 7             | 7
602             | 406         | 0-0-1  | 5             | 5
603             | 405         | 1-0-1  | 5             | 10
603             | 403         | 1-0-0  | 5             | 5
604             | 401         | 1-0-1  | 3             | 6
604             | 403         | 1-0-0  | 3             | 3
605             | 405         | 1-0-1  | 7             | 14

create table PRESCRIPTION_MEDICINE(prescription_id int ,medicine_id int ,dosage varchar (20) not null,duration_days int not null ,quantity int not null,primary key(prescription_id, medicine_id), foreign key(medicine_id) references medicine(medicine_id) ON DELETE RESTRICT,foreign key (prescription_id) references prescription(prescription_id) ON DELETE CASCADE);
Query OK, 0 rows affected (0.08 sec)


 select * from PRESCRIPTION_MEDICINE;
+-----------------+-------------+--------+---------------+----------+
| prescription_id | medicine_id | dosage | duration_days | quantity |
+-----------------+-------------+--------+---------------+----------+
|             601 |         401 | 1-0-1  |             5 |       10 |
|             601 |         403 | 1-0-0  |             5 |        5 |
|             602 |         403 | 1-0-0  |             7 |        7 |
|             602 |         406 | 0-0-1  |             5 |        5 |
|             603 |         403 | 1-0-0  |             5 |        5 |
|             603 |         405 | 1-0-1  |             5 |       10 |
|             604 |         401 | 1-0-1  |             3 |        6 |
|             604 |         403 | 1-0-0  |             3 |        3 |
|             605 |         405 | 1-0-1  |             7 |       14 |
+-----------------+-------------+--------+---------------+----------+
9 rows in set (0.00 sec)