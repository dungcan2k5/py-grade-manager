-- File SQL khởi tạo schema cho MariaDB (chỉ chứa cấu trúc bảng, không chứa dữ liệu)
-- Chạy tự động khi khởi tạo volume mới và khi deploy DB lên VPS (idempotent)

SET NAMES utf8mb4;

CREATE DATABASE IF NOT EXISTS marks_management
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;
USE marks_management;

CREATE TABLE IF NOT EXISTS students (
    student_id VARCHAR(8) NOT NULL PRIMARY KEY,
    full_name VARCHAR(255) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS subjects (
    subject_id INT AUTO_INCREMENT PRIMARY KEY,
    subject_name VARCHAR(255) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS accounts (
    username VARCHAR(50) PRIMARY KEY,
    password VARCHAR(255) NOT NULL,
    full_name VARCHAR(255) NOT NULL,
    role VARCHAR(20) DEFAULT 'Giảng viên'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS marks (
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_id VARCHAR(8) NOT NULL,
    subject_id INT NOT NULL,
    mark DECIMAL(3, 1) NOT NULL,
    status VARCHAR(10) DEFAULT 'Cấm thi',
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    last_updated_by VARCHAR(50),

    FOREIGN KEY (student_id) REFERENCES students(student_id),
    FOREIGN KEY (subject_id) REFERENCES subjects(subject_id),
    CONSTRAINT fk_marks_last_updated_by FOREIGN KEY (last_updated_by) REFERENCES accounts(username)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS lecturer_subjects (
    username VARCHAR(50) NOT NULL,
    subject_id INT NOT NULL,
    PRIMARY KEY (username, subject_id),
    CONSTRAINT fk_ls_username FOREIGN KEY (username) REFERENCES accounts(username) ON DELETE CASCADE,
    CONSTRAINT fk_ls_subject FOREIGN KEY (subject_id) REFERENCES subjects(subject_id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Đảm bảo đồng bộ nếu bảng đã được tạo từ trước
ALTER TABLE accounts ADD COLUMN IF NOT EXISTS full_name VARCHAR(255) NOT NULL DEFAULT '';
ALTER TABLE marks ADD COLUMN IF NOT EXISTS last_updated_by VARCHAR(50);
ALTER TABLE marks ADD CONSTRAINT fk_marks_last_updated_by
    FOREIGN KEY IF NOT EXISTS (last_updated_by) REFERENCES accounts(username);
