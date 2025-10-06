-- AI Academic Assistant Database Setup
-- Run this script in MySQL to create the database and tables

-- Create database
CREATE DATABASE IF NOT EXISTS ai_academic_assistant;
USE ai_academic_assistant;

-- Create files table
CREATE TABLE IF NOT EXISTS files (
    id INT AUTO_INCREMENT PRIMARY KEY,
    filename VARCHAR(255) NOT NULL,
    original_filename VARCHAR(255) NOT NULL,
    upload_date DATETIME DEFAULT CURRENT_TIMESTAMP,
    file_path VARCHAR(500) NOT NULL,
    extracted_text LONGTEXT,
    summary LONGTEXT,
    user_id INT DEFAULT 1
);

-- Create chat_messages table
CREATE TABLE IF NOT EXISTS chat_messages (
    id INT AUTO_INCREMENT PRIMARY KEY,
    file_id INT,
    message TEXT NOT NULL,
    response TEXT NOT NULL,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (file_id) REFERENCES files(id) ON DELETE CASCADE
);

-- Create quiz_questions table
CREATE TABLE IF NOT EXISTS quiz_questions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    file_id INT,
    question TEXT NOT NULL,
    options JSON NOT NULL,
    correct_answer VARCHAR(10) NOT NULL,
    explanation TEXT,
    created_date DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (file_id) REFERENCES files(id) ON DELETE CASCADE
);

-- Create quiz_results table
CREATE TABLE IF NOT EXISTS quiz_results (
    id INT AUTO_INCREMENT PRIMARY KEY,
    file_id INT,
    user_answers JSON NOT NULL,
    score INT NOT NULL,
    total_questions INT NOT NULL,
    completed_date DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (file_id) REFERENCES files(id) ON DELETE CASCADE
);

-- Insert sample data (optional)
INSERT INTO files (filename, original_filename, file_path, extracted_text, summary) VALUES
('sample.pdf', 'sample.pdf', '/uploads/sample.pdf', 'This is sample text content for testing purposes.', 'This is a sample summary of the uploaded content.');

-- Show tables
SHOW TABLES;