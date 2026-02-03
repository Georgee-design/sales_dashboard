-- Create and populate sales database

-- Products Table
CREATE TABLE IF NOT EXISTS products (
    product_id INTEGER PRIMARY KEY,
    product_name VARCHAR(100),
    category VARCHAR(50),
    unit_price DECIMAL(10,2),
    cost_price DECIMAL(10,2),
    stock_quantity INTEGER
);

INSERT INTO products VALUES
(1, 'Quantum Laptop Pro', 'Electronics', 1299.99, 850.00, 150),
(2, 'Solar Charger X4', 'Electronics', 89.99, 45.00, 300),
(3, 'Eco Water Bottle', 'Home & Garden', 34.99, 12.00, 500),
(4, 'Zen Desk Chair', 'Furniture', 299.99, 180.00, 120),
(5, 'Bluetooth Noise Cancelling Headphones', 'Electronics', 199.99, 110.00, 250),
(6, 'Smart Fitness Watch', 'Wearables', 249.99, 150.00, 180),
(7, 'Organic Cotton T-Shirt', 'Apparel', 29.99, 8.00, 400),
(8, 'Wireless Gaming Mouse', 'Electronics', 79.99, 35.00, 350),
(9, 'Yoga Mat Premium', 'Fitness', 49.99, 18.00, 280),
(10, 'Portable Projector', 'Electronics', 349.99, 220.00, 90);

-- Customers Table
CREATE TABLE IF NOT EXISTS customers (
    customer_id INTEGER PRIMARY KEY,
    customer_name VARCHAR(100),
    email VARCHAR(100),
    region VARCHAR(50),
    customer_since DATE,
    tier VARCHAR(20)
);

INSERT INTO customers VALUES
(1, 'Alex Johnson', 'alex@techcorp.com', 'North America', '2022-01-15', 'Gold'),
(2, 'Maria Garcia', 'maria@innovate.io', 'Europe', '2021-03-22', 'Platinum'),
(3, 'David Chen', 'david@quantum.com', 'Asia', '2023-05-10', 'Silver'),
(4, 'Sarah Williams', 'sarah@nexus.com', 'North America', '2020-11-30', 'Platinum'),
(5, 'James Wilson', 'james@alpha.com', 'Europe', '2022-08-14', 'Gold'),
(6, 'Lisa Brown', 'lisa@zenith.com', 'Asia', '2021-07-19', 'Silver'),
(7, 'Robert Taylor', 'robert@orbit.com', 'North America', '2023-02-28', 'Bronze'),
(8, 'Emma Davis', 'emma@vertex.com', 'Europe', '2020-12-05', 'Platinum'),
(9, 'Michael Lee', 'michael@pulse.com', 'Asia', '2022-04-18', 'Gold'),
(10, 'Sophia Martinez', 'sophia@apex.com', 'North America', '2021-09-25', 'Silver');

-- Sales Table
CREATE TABLE IF NOT EXISTS sales (
    sale_id INTEGER PRIMARY KEY,
    product_id INTEGER,
    customer_id INTEGER,
    sale_date DATE,
    quantity INTEGER,
    unit_price DECIMAL(10,2),
    discount DECIMAL(5,2),
    total_amount DECIMAL(10,2),
    payment_method VARCHAR(20),
    FOREIGN KEY (product_id) REFERENCES products(product_id),
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
);

-- Generate sales data for the past 12 months
INSERT INTO sales VALUES
(1, 1, 2, '2024-01-15', 2, 1299.99, 0.10, 2339.98, 'Credit Card'),
(2, 3, 5, '2024-01-20', 5, 34.99, 0.05, 166.20, 'PayPal'),
(3, 5, 1, '2024-02-05', 1, 199.99, 0.00, 199.99, 'Credit Card'),
(4, 2, 8, '2024-02-10', 3, 89.99, 0.15, 229.47, 'Bank Transfer'),
(5, 4, 4, '2024-02-28', 1, 299.99, 0.20, 239.99, 'Credit Card'),
(6, 6, 3, '2024-03-12', 2, 249.99, 0.10, 449.98, 'PayPal'),
(7, 8, 6, '2024-03-20', 4, 79.99, 0.05, 303.96, 'Credit Card'),
(8, 10, 9, '2024-03-25', 1, 349.99, 0.00, 349.99, 'Bank Transfer'),
(9, 7, 7, '2024-04-02', 10, 29.99, 0.25, 224.93, 'Credit Card'),
(10, 9, 2, '2024-04-15', 3, 49.99, 0.10, 134.97, 'PayPal');

-- Employees Table
CREATE TABLE IF NOT EXISTS employees (
    employee_id INTEGER PRIMARY KEY,
    employee_name VARCHAR(100),
    department VARCHAR(50),
    hire_date DATE,
    salary DECIMAL(10,2),
    commission_rate DECIMAL(5,2)
);

INSERT INTO employees VALUES
(1, 'John Smith', 'Sales', '2020-03-15', 55000.00, 0.05),
(2, 'Emily Davis', 'Marketing', '2021-06-22', 48000.00, 0.03),
(3, 'Michael Brown', 'Sales', '2022-01-10', 52000.00, 0.07),
(4, 'Sarah Wilson', 'Operations', '2020-11-30', 60000.00, 0.02),
(5, 'David Miller', 'Sales', '2023-02-28', 50000.00, 0.06);