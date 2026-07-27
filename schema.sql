-- Step 1: Create Database
CREATE DATABASE IF NOT EXISTS market_data;
USE market_data;

-- Step 2: Create the streaming table
CREATE TABLE IF NOT EXISTS crypto_ticks (
    id INT AUTO_INCREMENT PRIMARY KEY,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
    asset VARCHAR(20) NOT NULL,
    price DECIMAL(10, 2) NOT NULL,
    volume INT NOT NULL,
    buy_sell VARCHAR(10) NOT NULL
);

-- Quick test check
SELECT * FROM crypto_ticks ORDER BY id DESC LIMIT 10;