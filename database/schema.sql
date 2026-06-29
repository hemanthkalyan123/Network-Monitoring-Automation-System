-- Active: 1781428101732@@127.0.0.1@3306@network_monitor



CREATE DATABASE network_monitor;

USE network_monitor;

CREATE TABLE devices(
    id INT AUTO_INCREMENT PRIMARY KEY,
    hostname VARCHAR(100),
    ip_address VARCHAR(50)
);

CREATE TABLE metrics(
    id INT AUTO_INCREMENT PRIMARY KEY,
    device_id INT,
    cpu_usage FLOAT,
    memory_usage FLOAT,
    bandwidth FLOAT,
    status VARCHAR(20),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO devices(hostname, ip_address)
VALUES
('Router1', '192.168.1.1'),
('Switch1', '192.168.1.2'),
('Firewall1', '192.168.1.3'),
('Server1', '192.168.1.4');

SHOW TABLES;
DESCRIBE devices;
DESCRIBE metrics;