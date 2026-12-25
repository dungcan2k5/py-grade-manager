-- File SQL khởi tạo schema cho MariaDB
-- Docker Compose tự động chạy file này ở lần khởi tạo volume đầu tiên (/docker-entrypoint-initdb.d/init.sql)
-- Nếu chạy MariaDB trực tiếp trên máy (local), hãy chạy/import file này vào database đã cấu hình trong .env

SET NAMES utf8mb4;
-- Định nghĩa các bảng của bạn bên dưới, ví dụ:
-- CREATE TABLE IF NOT EXISTS users (
--     id INT AUTO_INCREMENT PRIMARY KEY,
--     username VARCHAR(50) NOT NULL UNIQUE,
--     password_hash VARCHAR(255) NOT NULL,
--     role ENUM('admin', 'lecturer') NOT NULL DEFAULT 'lecturer',
--     created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
-- ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;


CREATE DATABASE IF NOT EXISTS marks_management;
USE marks_management;

CREATE TABLE IF NOT EXISTS students (
    student_id VARCHAR(8) NOT NULL PRIMARY KEY,
    full_name VARCHAR(255) NOT NULL
);

CREATE TABLE IF NOT EXISTS subjects (
    subject_id INT AUTO_INCREMENT PRIMARY KEY,
    subject_name VARCHAR(255) NOT NULL
);

CREATE TABLE IF NOT EXISTS accounts (
    username VARCHAR(50) PRIMARY KEY,
    password VARCHAR(255) NOT NULL,
    role VARCHAR(20) DEFAULT 'Giảng viên'
);

CREATE TABLE IF NOT EXISTS marks (
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_id VARCHAR(8) NOT NULL,
    subject_id INT NOT NULL,
    mark DECIMAL(3, 1) NOT NULL,
    status VARCHAR(10) DEFAULT 'Cấm thi',
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (student_id) REFERENCES students(student_id),
    FOREIGN KEY (subject_id) REFERENCES subjects(subject_id)
);