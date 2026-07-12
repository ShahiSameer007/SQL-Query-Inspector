/*
-----------------------------------------
Project : SQL Query Inspector
Author  : Sameer
Database: MySQL
-----------------------------------------
*/

CREATE DATABASE sql_query_inspector;

USE sql_query_inspector;


-- Create history table
CREATE TABLE analysis_history (
    id INT AUTO_INCREMENT PRIMARY KEY,
    query_text TEXT NOT NULL,
    query_type VARCHAR(20) NOT NULL,
    assessment VARCHAR(20) NOT NULL,
    insights TEXT,
    analyzed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);


show tables;

describe analysis_history;


SELECT * FROM analysis_history;