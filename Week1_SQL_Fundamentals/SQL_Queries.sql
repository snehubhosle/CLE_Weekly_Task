
-- Name: Snehal Annasaheb Bhosale
-- Program: Celebal Learning Program
-- Branch: B. Tech. Computer Engineering
-- College: Sanjivani College of Engineering, Kopargaon
-- Trainer / Engineer: Ms. Anuja
-- Tools Used: VS Code, MySQL


CREATE DATABASE IF NOT EXISTS employee_management;
USE employee_management;
-- Departments table
CREATE TABLE Departments (
    dept_id   INT PRIMARY KEY,
    dept_name VARCHAR(50) NOT NULL,
    location  VARCHAR(50)
);
 
-- Employees table
CREATE TABLE Employees (
    emp_id    INT PRIMARY KEY,
    emp_name  VARCHAR(100) NOT NULL,
    dept_id   INT NULL,
    salary    INT,
    hire_date DATE,
    FOREIGN KEY (dept_id) REFERENCES Departments(dept_id)
);
 
-- Projects table
CREATE TABLE Projects (
    project_id   INT PRIMARY KEY,
    project_name VARCHAR(100) NOT NULL,
    emp_id       INT,
    FOREIGN KEY (emp_id) REFERENCES Employees(emp_id)
);
 
-- Insert sample data
INSERT INTO Departments VALUES
    (1, 'IT', 'Pune'),
    (2, 'HR', 'Mumbai'),
    (3, 'Finance', 'Pune'),
    (4, 'Marketing', 'Nagpur'),
    (5, 'Sales', 'Mumbai');
 
INSERT INTO Employees VALUES
    (1, 'Rahul Sharma', 1, 65000, '2021-03-15'),
    (2, 'Priya Patil', 1, 48000, '2023-02-10'),
    (3, 'Amit Verma', 1, 72000, '2020-07-01'),
    (4, 'Sneha Kulkarni', 1, 42000, '2023-06-20'),
    (5, 'Rohan Desai', 1, 55000, '2022-09-12'),
    (6, 'Neha Joshi', 1, 38000, '2024-01-08'),
    (7, 'Karan Mehta', 2, 45000, '2021-11-05'),
    (8, 'Anjali Rao', 2, 52000, '2022-04-18'),
    (9, 'Vikas Singh', 3, 80000, '2019-05-23'),
    (10, 'Pooja Nair', 3, 62000, '2021-08-30'),
    (11, 'Suresh Iyer', 3, 62000, '2023-03-14'),
    (12, 'Meera Shah', 4, 47000, '2022-12-01'),
    (13, 'Arjun Reddy', 4, 51000, '2023-09-25'),
    (14, 'Divya Menon', 5, 39000, '2024-02-14'),
    (15, 'Manish Gupta', 5, 61000, '2020-10-19'),
    (16, 'Ritu Bansal', NULL, 35000, '2024-05-06'),
    (17, 'Tanvi Kapoor', 3, 58000, '2022-01-17');
 
INSERT INTO Projects VALUES
    (1, 'Website Redesign', 1),
    (2, 'Mobile App', 2),
    (3, 'Payroll Automation', 9),
    (4, 'Data Warehouse', 3),
    (5, 'Recruitment Portal', 7),
    (6, 'Ad Campaign', 12),
    (7, 'CRM Integration', 15),
    (8, 'Budget Planning', 10);
    
-- Q1: Write a SQL query to display all columns from the Employees table.
SELECT *
FROM Employees;

-- Q2: Write a query to display employees whose salary is greater than 50,000.
SELECT emp_id, emp_name, salary
FROM Employees
WHERE salary > 50000;

-- Q3: Write a query to display employees who: work in the IT department; 
-- have a salary greater than 40,000; and were hired after 1st January 2023.
SELECT e.emp_id, e.emp_name, d.dept_name, e.salary, e.hire_date
FROM Employees e
JOIN Departments d ON e.dept_id = d.dept_id
WHERE d.dept_name = 'IT'
  AND e.salary > 40000
  AND e.hire_date > '2023-01-01';

-- Q4: Top 5 highest-paid employees
SELECT emp_id, emp_name, salary
FROM Employees
ORDER BY salary DESC, emp_id ASC   -- emp_id breaks ties
LIMIT 5;

-- Q5: Number of employees in each department
SELECT d.dept_name,
       COUNT(e.emp_id) AS total_employees
FROM Departments d
LEFT JOIN Employees e ON d.dept_id = e.dept_id
GROUP BY d.dept_name
ORDER BY total_employees DESC;

-- Q6: Average salary per department
SELECT d.dept_name,
       ROUND(AVG(e.salary), 2) AS avg_salary
FROM Employees e
JOIN Departments d ON e.dept_id = d.dept_id
GROUP BY d.dept_name
ORDER BY avg_salary DESC;

-- Q7: Departments with average salary above 60000
SELECT d.dept_name,
       ROUND(AVG(e.salary), 2) AS avg_salary
FROM Employees e
JOIN Departments d ON e.dept_id = d.dept_id
GROUP BY d.dept_name
HAVING AVG(e.salary) > 60000;

-- Q8: Employee names with department names (INNER JOIN)
SELECT e.emp_name, d.dept_name
FROM Employees e
INNER JOIN Departments d ON e.dept_id = d.dept_id
ORDER BY e.emp_id;

-- Q9: All employees, even those without a department (LEFT JOIN)
SELECT e.emp_name, d.dept_name
FROM Employees e
LEFT JOIN Departments d ON e.dept_id = d.dept_id
ORDER BY e.emp_id;

-- Q10: Employee, department and project details (3-table JOIN)
SELECT e.emp_name, d.dept_name, p.project_name
FROM Employees e
JOIN Departments d ON e.dept_id = d.dept_id
JOIN Projects p    ON e.emp_id  = p.emp_id
ORDER BY e.emp_id;

-- Q11: Employees earning above the overall average salary
WITH avg_cte AS (
    SELECT AVG(salary) AS overall_avg
    FROM Employees
)
SELECT e.emp_id, e.emp_name, e.salary
FROM Employees e
CROSS JOIN avg_cte a
WHERE e.salary > a.overall_avg
ORDER BY e.salary DESC;

-- Q12: Department statistics using a CTE
WITH dept_stats AS (
    SELECT dept_id,
           COUNT(*)              AS total_employees,
           ROUND(AVG(salary), 2) AS avg_salary
    FROM Employees
    GROUP BY dept_id
)
SELECT d.dept_name, s.total_employees, s.avg_salary
FROM dept_stats s
JOIN Departments d ON s.dept_id = d.dept_id
WHERE s.total_employees > 5;

-- Q13: Unique row number based on salary (highest first)
SELECT emp_id, emp_name, salary,
       ROW_NUMBER() OVER (ORDER BY salary DESC, emp_id) AS row_num
FROM Employees
ORDER BY row_num;

-- Q14: Rank employees by salary within each department
SELECT d.dept_name, e.emp_name, e.salary,
       RANK()       OVER w AS salary_rank,
       DENSE_RANK() OVER w AS dense_salary_rank
FROM Employees e
JOIN Departments d ON e.dept_id = d.dept_id
WINDOW w AS (PARTITION BY e.dept_id ORDER BY e.salary DESC)
ORDER BY d.dept_name, salary_rank, e.emp_id;


-- Q15: Running total of salaries ordered by joining date
SELECT emp_id, emp_name, hire_date, salary,
       SUM(salary) OVER (ORDER BY hire_date) AS running_total
FROM Employees
ORDER BY hire_date;
