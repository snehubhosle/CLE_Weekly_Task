# SQL Assignment - Week: 1

-- Name: Snehal Annasaheb Bhosale
-- Program: Celebal Learning Program
-- Branch: B. Tech. Computer Engineering
-- College: Sanjivani College of Engineering, Kopargaon
-- E-Mail: snehalbhosale1807@gmail.com
-- Trainer / Engineer: Ms. Anuja
-- Tools Used: VS Code, MySQL

## Overview
This assignment focuses on practicing SQL queries using **MySQL** and **Visual Studio Code (VS Code)**. It covers basic to advanced SQL concepts, including data retrieval, filtering, joins, grouping, Common Table Expressions (CTEs), and window functions.

The main objective is to understand how to retrieve, filter, analyze, and organize data from relational databases using SQL.

## Tools and Technologies
- **MySQL:** For creating databases, managing tables, and executing SQL queries.
- **VS Code:** For writing and organizing SQL scripts.
- **SQL:** For retrieving and analyzing data.

## Topics Covered
1. SELECT statements
2. WHERE clause and filtering conditions
3. ORDER BY and LIMIT
4. Aggregate functions (COUNT, AVG, SUM)
5. GROUP BY and HAVING
6. INNER JOIN and LEFT JOIN
7. Multiple table joins
8. Common Table Expressions (CTEs)
9. Window functions
10. ROW_NUMBER(), RANK(), and DENSE_RANK()
11. Running totals using SUM() OVER()
12. SQL query execution order

## Assignment Questions

| No. | Question / Task | SQL Concept |
|---|---|---|
| 1 | Display all employee details. | SELECT |
| 2 | Find employees earning more than 50,000. | WHERE |
| 3 | Filter IT employees with salary above 40,000 hired after 1st January 2023. | Multiple Filters |
| 4 | Display the top 5 highest-paid employees. | ORDER BY, LIMIT |
| 5 | Find the total number of employees in each department. | GROUP BY, COUNT |
| 6 | Calculate the average salary in each department. | GROUP BY, AVG |
| 7 | Display departments with an average salary above 60,000. | HAVING |
| 8 | Display employee names with their department names. | INNER JOIN |
| 9 | Display all employees, including those without a department. | LEFT JOIN |
| 10 | Display employee names, department names, and project names. | Multiple JOINs |
| 11 | Find employees earning more than the overall average salary using a CTE. | CTE |
| 12 | Find departments having more than 5 employees using a CTE. | CTE, GROUP BY |
| 13 | Assign unique row numbers based on employee salaries. | ROW_NUMBER() |
| 14 | Rank employees by salary within each department. | RANK(), DENSE_RANK() |
| 15 | Calculate the running total of salaries based on joining dates. | SUM() OVER() |

## Database Structure

The assignment uses an Employee Management Database with the following tables:

- **Employees:** Stores employee details such as employee ID, name, salary, department ID, and joining date.
- **Departments:** Stores department IDs and department names.
- **Projects:** Stores project details and employee project assignments.

These tables are used to practice SQL operations and understand relationships between multiple tables.

## Learning Objectives

By completing this assignment, I learned how to:

- Retrieve specific information from database tables.
- Apply filtering conditions to get required records.
- Sort and limit query results.
- Use aggregate functions to summarize data.
- Combine information from multiple tables using joins.
- Use CTEs to make complex queries easier to understand.
- Apply window functions for ranking and analytical operations.
- Calculate running totals and perform department-wise analysis.

## Execution and Submission

1. Create the required database and tables in MySQL.
2. Insert sample employee, department, and project records.
3. Write all 15 SQL queries.
4. Execute each query and verify the output.
5. Save the queries in a `.sql` file.
6. Capture screenshots showing query execution and results.
7. Organize the SQL scripts and screenshots for submission.

## Conclusion

This assignment provided practical experience with SQL, starting from basic data retrieval and filtering to advanced concepts such as CTEs and window functions. It helped improve my understanding of relational databases and strengthened my ability to write queries for real-world data analysis tasks.