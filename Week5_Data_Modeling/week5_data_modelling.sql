-- Week 5 - Data Modelling Assignment | Celebal Learning Program
-- Run this whole script in MySQL Workbench (MySQL 8.0)

-- ========== DATABASE SETUP (OLTP) ==========
-- Create and select the OLTP database
CREATE DATABASE IF NOT EXISTS retail_oltp;
USE retail_oltp;

-- Customers table
CREATE TABLE customers (
    customer_id   INT PRIMARY KEY,
    customer_name VARCHAR(100) NOT NULL,
    city          VARCHAR(50)
);

-- Products table
CREATE TABLE products (
    product_id   INT PRIMARY KEY,
    product_name VARCHAR(100) NOT NULL,
    category     VARCHAR(50),
    price        INT
);

-- Orders table
CREATE TABLE orders (
    order_id    INT PRIMARY KEY,
    customer_id INT NOT NULL,
    order_date  DATE NOT NULL,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
);

-- Order items table (one row per product in an order)
CREATE TABLE order_items (
    order_id   INT,
    product_id INT,
    quantity   INT NOT NULL,
    unit_price INT NOT NULL,
    PRIMARY KEY (order_id, product_id),
    FOREIGN KEY (order_id) REFERENCES orders(order_id),
    FOREIGN KEY (product_id) REFERENCES products(product_id)
);

-- Insert sample data
INSERT INTO customers VALUES
    (1, 'Rahul Sharma', 'Pune'),
    (2, 'Priya Patil', 'Mumbai'),
    (3, 'Amit Verma', 'Nashik'),
    (4, 'Sneha Kulkarni', 'Nagpur');

INSERT INTO products VALUES
    (101, 'Laptop', 'Electronics', 55000),
    (102, 'Mouse', 'Electronics', 500),
    (103, 'Office Chair', 'Furniture', 7000),
    (104, 'Notebook', 'Stationery', 60),
    (105, 'Headphones', 'Electronics', 2000);

INSERT INTO orders VALUES
    (1001, 1, '2025-01-10'),
    (1002, 2, '2025-01-18'),
    (1003, 1, '2025-02-05'),
    (1004, 3, '2025-02-20'),
    (1005, 4, '2025-03-08'),
    (1006, 2, '2025-03-15');

INSERT INTO order_items VALUES
    (1001, 101, 1, 55000),
    (1001, 102, 2, 500),
    (1002, 103, 1, 7000),
    (1003, 105, 1, 2000),
    (1003, 104, 10, 60),
    (1004, 102, 1, 500),
    (1005, 101, 1, 55000),
    (1006, 105, 2, 2000),
    (1006, 104, 5, 60);

-- ========== Section 1: OLTP vs OLAP ==========

-- Q2. A Typical OLTP Query
USE retail_oltp;

SELECT o.order_id, o.order_date, c.customer_name,
       p.product_name, oi.quantity, oi.unit_price
FROM orders o
JOIN customers c    ON o.customer_id = c.customer_id
JOIN order_items oi ON o.order_id = oi.order_id
JOIN products p     ON oi.product_id = p.product_id
WHERE o.order_id = 1003
ORDER BY oi.product_id;

-- Q3. A Typical OLAP Query on the OLTP Database
SELECT p.category,
       MONTH(o.order_date) AS month_no,
       SUM(oi.quantity * oi.unit_price) AS total_sales
FROM orders o
JOIN order_items oi ON o.order_id = oi.order_id
JOIN products p     ON oi.product_id = p.product_id
GROUP BY p.category, MONTH(o.order_date)
ORDER BY p.category, month_no;

-- ========== Section 2: Normalisation ==========

-- Q4. Unnormalised Table and Its Problems
CREATE TABLE orders_flat (
    order_id      INT,
    order_date    DATE,
    customer_name VARCHAR(100),
    customer_city VARCHAR(50),
    product_name  VARCHAR(100),
    category      VARCHAR(50),
    unit_price    INT,
    quantity      INT
);

INSERT INTO orders_flat VALUES
    (1001, '2025-01-10', 'Rahul Sharma', 'Pune', 'Laptop', 'Electronics', 55000, 1),
    (1001, '2025-01-10', 'Rahul Sharma', 'Pune', 'Mouse', 'Electronics', 500, 2),
    (1002, '2025-01-18', 'Priya Patil', 'Mumbai', 'Office Chair', 'Furniture', 7000, 1),
    (1003, '2025-02-05', 'Rahul Sharma', 'Pune', 'Headphones', 'Electronics', 2000, 1),
    (1003, '2025-02-05', 'Rahul Sharma', 'Pune', 'Notebook', 'Stationery', 60, 10),
    (1004, '2025-02-20', 'Amit Verma', 'Nashik', 'Mouse', 'Electronics', 500, 1),
    (1005, '2025-03-08', 'Sneha Kulkarni', 'Nagpur', 'Laptop', 'Electronics', 55000, 1),
    (1006, '2025-03-15', 'Priya Patil', 'Mumbai', 'Headphones', 'Electronics', 2000, 2),
    (1006, '2025-03-15', 'Priya Patil', 'Mumbai', 'Notebook', 'Stationery', 60, 5);

SELECT customer_name, customer_city, COUNT(*) AS times_repeated
FROM orders_flat
GROUP BY customer_name, customer_city
ORDER BY times_repeated DESC, customer_name;

-- Q6. Verify the Normalised Design
SELECT o.order_id, o.order_date, c.customer_name, c.city AS customer_city,
       p.product_name, p.category, oi.unit_price, oi.quantity
FROM orders o
JOIN customers c    ON o.customer_id = c.customer_id
JOIN order_items oi ON o.order_id = oi.order_id
JOIN products p     ON oi.product_id = p.product_id
ORDER BY o.order_id, p.product_id;

-- ========== Section 3: Star Schema, Facts and Dimensions ==========

-- Q8. Create the Star Schema (Data Warehouse)
-- Create and select the data warehouse database
CREATE DATABASE IF NOT EXISTS retail_dw;
USE retail_dw;

-- Date dimension
CREATE TABLE dim_date (
    date_key     INT PRIMARY KEY,
    full_date    DATE NOT NULL,
    day_of_month INT,
    month_no     INT,
    month_name   VARCHAR(20),
    quarter_no   INT,
    year_no      INT
);

-- Product dimension (SCD Type 1)
CREATE TABLE dim_product (
    product_key  INT AUTO_INCREMENT PRIMARY KEY,
    product_id   INT NOT NULL,
    product_name VARCHAR(100),
    category     VARCHAR(50),
    price        INT
);

-- Customer dimension (SCD Type 2)
CREATE TABLE dim_customer (
    customer_key  INT AUTO_INCREMENT PRIMARY KEY,
    customer_id   INT NOT NULL,
    customer_name VARCHAR(100),
    city          VARCHAR(50),
    start_date    DATE NOT NULL,
    end_date      DATE NOT NULL,
    is_current    TINYINT NOT NULL
);

-- Fact table
CREATE TABLE fact_sales (
    sales_key    INT AUTO_INCREMENT PRIMARY KEY,
    order_id     INT NOT NULL,
    date_key     INT NOT NULL,
    product_key  INT NOT NULL,
    customer_key INT NOT NULL,
    quantity     INT NOT NULL,
    unit_price   INT NOT NULL,
    total_amount INT NOT NULL,
    FOREIGN KEY (date_key)     REFERENCES dim_date(date_key),
    FOREIGN KEY (product_key)  REFERENCES dim_product(product_key),
    FOREIGN KEY (customer_key) REFERENCES dim_customer(customer_key)
);

-- Q9. Load the Date Dimension
INSERT INTO dim_date
    (date_key, full_date, day_of_month, month_no, month_name, quarter_no, year_no)
WITH RECURSIVE dates AS (
    SELECT DATE('2025-01-01') AS dt
    UNION ALL
    SELECT dt + INTERVAL 1 DAY FROM dates WHERE dt < '2025-12-31'
)
SELECT CAST(DATE_FORMAT(dt, '%Y%m%d') AS UNSIGNED),
       dt, DAY(dt), MONTH(dt), MONTHNAME(dt), QUARTER(dt), YEAR(dt)
FROM dates;

SELECT COUNT(*) AS total_days, MIN(full_date) AS first_day, MAX(full_date) AS last_day
FROM dim_date;

SELECT * FROM dim_date
WHERE full_date BETWEEN '2025-01-10' AND '2025-01-12';

-- Q10. Load the Product and Customer Dimensions
INSERT INTO dim_product (product_id, product_name, category, price)
SELECT product_id, product_name, category, price
FROM retail_oltp.products;

INSERT INTO dim_customer
    (customer_id, customer_name, city, start_date, end_date, is_current)
SELECT customer_id, customer_name, city, '2025-01-01', '9999-12-31', 1
FROM retail_oltp.customers;

SELECT * FROM dim_product;

SELECT * FROM dim_customer;

-- Q11. Load the Fact Table
INSERT INTO fact_sales
    (order_id, date_key, product_key, customer_key, quantity, unit_price, total_amount)
SELECT o.order_id,
       CAST(DATE_FORMAT(o.order_date, '%Y%m%d') AS UNSIGNED),
       dp.product_key,
       dc.customer_key,
       oi.quantity,
       oi.unit_price,
       oi.quantity * oi.unit_price
FROM retail_oltp.orders o
JOIN retail_oltp.order_items oi ON o.order_id = oi.order_id
JOIN dim_product dp  ON oi.product_id = dp.product_id
JOIN dim_customer dc ON o.customer_id = dc.customer_id
                    AND o.order_date BETWEEN dc.start_date AND dc.end_date
LEFT JOIN fact_sales f ON f.order_id = o.order_id
WHERE f.order_id IS NULL
ORDER BY o.order_id, oi.product_id;

SELECT * FROM fact_sales ORDER BY sales_key;

-- ========== Section 4: Slowly Changing Dimensions (SCD) ==========

-- Q13. Implement SCD Type 1 (Product Dimension)
SET SQL_SAFE_UPDATES = 0;

-- Before the change
SELECT product_key, product_id, product_name FROM dim_product WHERE product_id = 103;

-- Step 1: the change happens in the source (OLTP) system
UPDATE retail_oltp.products
SET product_name = 'Ergonomic Office Chair'
WHERE product_id = 103;

-- Step 2: overwrite the value in the dimension (Type 1)
UPDATE dim_product dp
JOIN retail_oltp.products p ON dp.product_id = p.product_id
SET dp.product_name = p.product_name,
    dp.category     = p.category,
    dp.price        = p.price
WHERE dp.product_id = 103;

-- After the change
SELECT product_key, product_id, product_name FROM dim_product WHERE product_id = 103;

-- Q14. Implement SCD Type 2 (Customer Dimension)
SET SQL_SAFE_UPDATES = 0;

-- Step 1: the change happens in the source (OLTP) system
UPDATE retail_oltp.customers
SET city = 'Bangalore'
WHERE customer_id = 1;

-- Step 2: close the old row of the customer
UPDATE dim_customer
SET end_date = '2025-03-31', is_current = 0
WHERE customer_id = 1 AND is_current = 1;

-- Step 3: add a new row with the new city
INSERT INTO dim_customer
    (customer_id, customer_name, city, start_date, end_date, is_current)
SELECT customer_id, customer_name, city, '2025-04-01', '9999-12-31', 1
FROM retail_oltp.customers
WHERE customer_id = 1;

SELECT * FROM dim_customer
WHERE customer_id = 1
ORDER BY customer_key;

-- ========== Section 5: Mini Project - Analysis on the Star Schema ==========

-- Q15. New Sale After the Change
-- New order in the OLTP system
INSERT INTO retail_oltp.orders VALUES (1007, 1, '2025-04-10');

INSERT INTO retail_oltp.order_items VALUES
    (1007, 102, 3, 500),
    (1007, 105, 1, 2000);

-- Load only the new order into the fact table
INSERT INTO fact_sales
    (order_id, date_key, product_key, customer_key, quantity, unit_price, total_amount)
SELECT o.order_id,
       CAST(DATE_FORMAT(o.order_date, '%Y%m%d') AS UNSIGNED),
       dp.product_key,
       dc.customer_key,
       oi.quantity,
       oi.unit_price,
       oi.quantity * oi.unit_price
FROM retail_oltp.orders o
JOIN retail_oltp.order_items oi ON o.order_id = oi.order_id
JOIN dim_product dp  ON oi.product_id = dp.product_id
JOIN dim_customer dc ON o.customer_id = dc.customer_id
                    AND o.order_date BETWEEN dc.start_date AND dc.end_date
LEFT JOIN fact_sales f ON f.order_id = o.order_id
WHERE f.order_id IS NULL
ORDER BY o.order_id, oi.product_id;

SELECT f.order_id, d.full_date, dc.customer_name, dc.city, f.total_amount
FROM fact_sales f
JOIN dim_date d      ON f.date_key = d.date_key
JOIN dim_customer dc ON f.customer_key = dc.customer_key
WHERE dc.customer_id = 1
ORDER BY f.order_id, f.sales_key;

-- Q16. Total Sales by Customer City
SELECT dc.city, SUM(f.total_amount) AS total_sales
FROM fact_sales f
JOIN dim_customer dc ON f.customer_key = dc.customer_key
GROUP BY dc.city
ORDER BY total_sales DESC;

-- Q17. Monthly Sales Trend
SELECT d.year_no, d.month_no, d.month_name,
       SUM(f.quantity)     AS units_sold,
       SUM(f.total_amount) AS total_sales
FROM fact_sales f
JOIN dim_date d ON f.date_key = d.date_key
GROUP BY d.year_no, d.month_no, d.month_name
ORDER BY d.year_no, d.month_no;

-- Q18. Sales by Product and Category
SELECT p.category, p.product_name,
       SUM(f.quantity)     AS units_sold,
       SUM(f.total_amount) AS total_sales
FROM fact_sales f
JOIN dim_product p ON f.product_key = p.product_key
GROUP BY p.category, p.product_name
ORDER BY total_sales DESC;

