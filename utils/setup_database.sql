-- PostgreSQL Database Setup for Cosmofone
-- Run these commands in your PostgreSQL client (psql, pgAdmin, etc.)

-- Create database
CREATE DATABASE cosmofone_db;

-- Create user
CREATE USER cosmofone_user WITH PASSWORD 'your_password_here';

-- Grant privileges
GRANT ALL PRIVILEGES ON DATABASE cosmofone_db TO cosmofone_user;

-- Connect to the database and grant schema privileges
\c cosmofone_db;
GRANT ALL ON SCHEMA public TO cosmofone_user;
GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA public TO cosmofone_user;
GRANT ALL PRIVILEGES ON ALL SEQUENCES IN SCHEMA public TO cosmofone_user;

-- Verify connection
SELECT current_database(), current_user;
