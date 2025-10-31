CREATE DATABASE hotel_booking;
USE hotel_booking;

CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(255) UNIQUE,
    phone VARCHAR(20),
    id_proof VARCHAR(100)
);

CREATE TABLE hotels (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL
);

CREATE TABLE rooms (
    id INT AUTO_INCREMENT PRIMARY KEY,
    hotel_id INT,
    room_type VARCHAR(100),
    FOREIGN KEY (hotel_id) REFERENCES hotels(id)
);

CREATE TABLE bookings (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    hotel_id INT,
    room_type VARCHAR(100),
    date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    status VARCHAR(50) DEFAULT 'Booked',
    FOREIGN KEY (user_id) REFERENCES users(id),
    FOREIGN KEY (hotel_id) REFERENCES hotels(id)
);

-- Insert sample hotels and rooms
INSERT INTO hotels (name) VALUES 
('Grand Hotel'), 
('Sea View Resort'), 
('Mountain Inn'), 
('City Lodge');

INSERT INTO rooms (hotel_id, room_type) VALUES
(1, 'Single'), (1, 'Double'), (1, 'Suite'),
(2, 'Single'), (2, 'Double'),
(3, 'Single'), (3, 'Suite'),
(4, 'Double'), (4, 'Suite');
