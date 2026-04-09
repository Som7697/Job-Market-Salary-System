-- Database Schema for Job Market Analysis
-- Compatible with PostgreSQL, MySQL, and SQLite

-- 1. Main Jobs Table
CREATE TABLE IF NOT EXISTS jobs (
    job_id INTEGER PRIMARY KEY AUTOINCREMENT,
    job_title VARCHAR(255),
    salary_estimate VARCHAR(255),
    location VARCHAR(255),
    experience_level VARCHAR(50),
    company_size VARCHAR(50),
    industry VARCHAR(100),
    rating FLOAT,
    annual_salary_avg FLOAT,
    job_state VARCHAR(50)
);

-- 2. Skills Table (Normalized for Many-to-Many relationship)
CREATE TABLE IF NOT EXISTS job_skills (
    skill_id INTEGER PRIMARY KEY AUTOINCREMENT,
    job_id INTEGER,
    skill VARCHAR(100),
    FOREIGN KEY (job_id) REFERENCES jobs(job_id)
);
