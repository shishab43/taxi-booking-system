CREATE DATABASE taxi_booking;

USE taxi_booking;

CREATE TABLE customers (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255),
    dob VARCHAR(250),
    email VARCHAR(255) UNIQUE,
    password VARCHAR(255),
    phone VARCHAR(15)
);
select * from customers;
CREATE TABLE drivers (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255),
    dob DATE,
    email VARCHAR(255) UNIQUE,
    password VARCHAR(255),
    license_number VARCHAR(255),
    car_details VARCHAR(255),
    phone VARCHAR(15),
    gender ENUM('Male', 'Female', 'Other')
);


CREATE TABLE admin (
    id INT AUTO_INCREMENT PRIMARY KEY,
    email VARCHAR(255) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL
);

INSERT INTO admin (email, password) VALUES ('admin', 'admin1');

CREATE TABLE IF NOT EXISTS Booking (
    bookingId INT AUTO_INCREMENT PRIMARY KEY,
    pickupLocation VARCHAR(100) NOT NULL,
    dropoffLocation VARCHAR(100) NOT NULL,
    bookingDate DATE NOT NULL,
    bookingTime TIME NOT NULL,
    customerId INT NOT NULL,
    bookingStatus VARCHAR(20) DEFAULT 'pending',
    driverId INT,  -- Allow NULL for driverId
    adminId INT,   -- Allow NULL for adminId
    FOREIGN KEY (customerId) REFERENCES customers(id) ON DELETE CASCADE,
    FOREIGN KEY (driverId) REFERENCES drivers(id) ON DELETE CASCADE,
    FOREIGN KEY (adminId) REFERENCES admin(id) ON DELETE CASCADE
);


