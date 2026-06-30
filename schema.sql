-- MySQL Database Schema for VTU Mini-Project: Restaurant Billing System
CREATE DATABASE IF NOT EXISTS restaurant_billing_db;
USE restaurant_billing_db;

-- Drop tables if they already exist (for clean setup)
DROP TABLE IF EXISTS order_items;
DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS menu_items;

-- Table 1: Menu Items
CREATE TABLE menu_items (
    item_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    category VARCHAR(50) NOT NULL,
    price DOUBLE NOT NULL,
    is_available BOOLEAN DEFAULT TRUE
);

-- Table 2: Orders
CREATE TABLE orders (
    order_id INT AUTO_INCREMENT PRIMARY KEY,
    customer_name VARCHAR(100) NOT NULL,
    order_date DATETIME DEFAULT CURRENT_TIMESTAMP,
    subtotal DOUBLE NOT NULL,
    cgst DOUBLE NOT NULL,
    sgst DOUBLE NOT NULL,
    grand_total DOUBLE NOT NULL
);

-- Table 3: Order Items (Line Items)
CREATE TABLE order_items (
    order_item_id INT AUTO_INCREMENT PRIMARY KEY,
    order_id INT NOT NULL,
    item_name VARCHAR(100) NOT NULL,
    price DOUBLE NOT NULL,
    quantity INT NOT NULL,
    total DOUBLE NOT NULL,
    FOREIGN KEY (order_id) REFERENCES orders(order_id) ON DELETE CASCADE
);

-- Sample Menu Data Insertion (10 Sample Items)
INSERT INTO menu_items (name, category, price, is_available) VALUES
('Paneer Tikka', 'Food', 180.00, TRUE),
('Veg Crispy', 'Food', 150.00, TRUE),
('Gobi Manchurian', 'Food', 130.00, TRUE),
('French Fries', 'Food', 100.00, TRUE),
('Paneer Butter Masala', 'Food', 220.00, TRUE),
('Dal Makhani', 'Food', 180.00, TRUE),
('Veg Biryani', 'Food', 190.00, TRUE),
('Masala Chai', 'Beverage', 30.00, TRUE),
('Cold Coffee', 'Beverage', 90.00, TRUE),
('Fresh Lime Soda', 'Beverage', 60.00, TRUE);
