# Week 5 -- Data Modelling Assignment

## Overview

This assignment focuses on database design and data modelling using
MySQL. It uses a retail sales example to understand how transaction data
is organised and analysed.

## Topics Covered

-   **OLTP vs OLAP:** Difference between transaction processing and data
    analysis.
-   **Normalisation:** Applying 1NF, 2NF and 3NF to reduce duplicate
    data and avoid update, insert and delete anomalies.
-   **Star Schema:** Designing a data warehouse with a central fact
    table and dimension tables.
-   **Facts and Dimensions:** Understanding measures, descriptive data,
    grain and surrogate keys.
-   **Slowly Changing Dimensions (SCD):** Implementing Type 1 and Type 2
    to manage changes in dimension data.

## Assignment Work

1.  Created the `retail_oltp` database with customers, products, orders
    and order_items tables.
2.  Compared OLTP and OLAP queries using the retail data.
3.  Created a flat table and demonstrated data repetition and anomalies.
4.  Normalised the data into separate tables and verified the design
    using joins.
5.  Created the `retail_dw` data warehouse using a star schema:
    -   `fact_sales`
    -   `dim_customer`
    -   `dim_product`
    -   `dim_date`
6.  Loaded date, product, customer and sales data into the warehouse.
7.  Implemented **SCD Type 1** for product changes and **SCD Type 2**
    for customer city changes.
8.  Analysed sales by customer city, month, product and category.

## Tools Used

-   MySQL
-   MySQL Workbench
-   draw.io (Star Schema diagram)

## Key Learning Outcomes

-   Understand the purpose of OLTP and OLAP systems.
-   Design normalised relational tables.
-   Build a star schema for a data warehouse.
-   Use fact and dimension tables with surrogate keys.
-   Maintain historical customer information using SCD Type 2.
-   Write SQL queries for sales analysis.

## Author Details

-   **Name:** Snehal A. Bhosale
-   **College:** Sanjivani College of Engineering, Kopargaon
-   **Email:** snehalbhosale1807@gmail.com
