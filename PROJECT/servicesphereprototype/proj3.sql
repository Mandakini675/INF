-- Active: 1794506744958@@127.0.0.1@3306@servicesphereprototype
CREATE database servicesphereprototype;

use servicesphereprototype;
--customer table
CREATE Table customer(
    cust_id int PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(50) not null,
    phone VARCHAR(15) unique not null,
    dob date 
);
--provider tble
CREATE Table provider(
    provider_id int PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(50) NOT NULL,
    phone VARCHAR(15) unique not null,
    active BOOLEAN not null DEFAULT TRUE
);
--service table 
CREATE TABLE service(
    service_id int PRIMARY KEY AUTO_INCREMENT,
    service_name VARCHAR(100) UNIQUE not null,
    price DECIMAL(10,2) NOT NULL,
    duration_minutes int not null,
    active BOOLEAN not null DEFAULT True 
);



--4. provider_service
CREATE TABLE provider_service(
    provider_id int ,
    service_id int ,
    PRIMARY KEY(provider_id,service_id),
    Foreign Key (provider_id) REFERENCES provider(provider_id)
    ON DELETE CASCADE,
    Foreign Key (service_id) REFERENCES service(service_id)
    ON DELETE CASCADE
);


--5. booking
CREATE TABLE booking(
    booking_id	INT	PRIMARY KEY AUTO_INCREMENT,
    cust_id	INT NOT NULL,
    provider_id	INT NOT NULL,

    service_id	INT	NOT NULL,
    booking_date DATE NOT NULL,
    start_time	TIME NOT NULL,
    end_time  TIME	NOT NULL,
    amount	DECIMAL(10,2) NOT NULL,
    status	ENUM('Pending','Confirmed','Rejected','Completed','Cancelled')
        NOT NULL DEFAULT 'Pending',
    created_at	DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_booking_customer
        FOREIGN KEY (cust_id) REFERENCES customer(cust_id),

    CONSTRAINT fk_booking_provider
        FOREIGN KEY (provider_id) REFERENCES provider(provider_id),

    CONSTRAINT fk_booking_service
        FOREIGN KEY (service_id) REFERENCES service(service_id)
);
SHOW TABLES;
DESC customer;
DESC provider;
DESC service;
DESC provider_service;
DESC booking;
SHOW CREATE TABLE provider_service;
SHOW CREATE TABLE booking;

--INSERTING SERVICES ADMIN OFFERS 
INSERT INTO service (service_name, price, duration_minutes)
VALUES
('Floor Sweeping & Mopping', 250.00, 45),
('Dusting & Surface Cleaning', 250.00, 45),
('Kitchen Cleaning', 600.00, 90),
('Bathroom Cleaning', 500.00, 60),
('Sofa Cleaning', 800.00, 90),
('Full Home Cleaning', 1200.00, 180),

('Tap Repair / Replacement', 300.00, 45),
('Pipe Leakage Repair', 500.00, 60),
('Drain Blockage Removal', 400.00, 60),
('Toilet Repair', 500.00, 60),
('Water Tank Cleaning', 1000.00, 120),

('Fan Installation', 400.00, 45),
('Switch / Socket Repair', 250.00, 30),
('Light Installation', 300.00, 30),
('Electrical Wiring Repair', 600.00, 90),

('AC General Cleaning', 500.00, 60),
('AC Gas Refill', 1500.00, 90),
('AC Repair', 800.00, 90),
('AC Installation', 1500.00, 120),

('Door Repair', 500.00, 60),
('Door Lock Installation', 400.00, 45),
('Furniture Assembly', 800.00, 120),
('Shelf Installation', 400.00, 60),
('Window Repair', 500.00, 60),

('Haircut', 300.00, 30),
('Hair Styling', 500.00, 45),
('Facial', 800.00, 60),
('Face Massage', 500.00, 45),
('Manicure', 400.00, 45),
('Pedicure', 500.00, 60),

('Washing Machine Repair', 600.00, 90),
('Refrigerator Repair', 700.00, 90),
('Microwave Repair', 500.00, 60);

SELECT * FROM SERVICE;
INSERT INTO provider (name, phone, active)
VALUES
('Rahul Mehta', '9123456780', TRUE),
('Amit Joshi', '9123456781', TRUE),
('Vikas Yadav', '9123456782', TRUE),
('Suresh Khan', '9123456783', FALSE);

SELECT 
    s.service_id,
    s.service_name,
    COUNT(ps.provider_id) AS total_providers
FROM service s
LEFT JOIN provider_service ps
    ON s.service_id = ps.service_id
GROUP BY s.service_id, s.service_name;

SELECT * FROM provider;
SELECT * FROM customer;
select * from provider_service;
DESC service;
DESCRIBE provider_service;
DESCRIBE booking;
SELECT * FROM booking;

SELECT booking_id, provider_id, booking_date, start_time, end_time, status
FROM booking
WHERE provider_id = 1
AND booking_date = '2026-11-24';

SELECT booking_id, provider_id, booking_date, start_time, end_time, status
FROM booking
WHERE provider_id = 1
AND booking_date = '2026-11-24'
ORDER BY booking_id;

INSERT INTO provider (name, phone, active)
VALUES
('Amit Sharma', '9000000001', TRUE),
('Rahul Verma', '9000000002', TRUE),
('Vikas Patel', '9000000003', TRUE),
('Suresh Yadav', '9000000004', TRUE),
('Ankit Gupta', '9000000005', TRUE),
('Rohit Jain', '9000000006', TRUE),
('Deepak Mishra', '9000000007', TRUE),
('Manish Kumar', '9000000008', FALSE),
('Pankaj Singh', '9000000009', TRUE),
('Nitin Choudhary', '9000000010', TRUE),
('Ajay Tiwari', '9000000011', FALSE),
('Karan Malhotra', '9000000012', TRUE),
('Rajesh Soni', '9000000013', TRUE),
('Mohit Dubey', '9000000014', TRUE),
('Varun Agrawal', '9000000015', TRUE);