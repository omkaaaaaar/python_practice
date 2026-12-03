# SQL & Databases

The team works with finance and operations processes, which means databases are central to its work.

Think about a typical business scenario:

- A customer places an order.
- The system generates an invoice.
- The customer makes a payment.
- The finance team checks whether the invoice and payment match.
- A report is generated showing outstanding payments.
  All of this requires SQL and database knowledge.

Your PostgreSQL experience is an advantage. We'll use mostly standard SQL, explain MySQL differences, and focus on concepts that transfer between both databases.

## 1. Topic Priority

SQL fundamentals Must know
INNER, LEFT, RIGHT, FULL JOIN Must know
GROUP BY vs HAVING Must know
WHERE vs HAVING Must know
Primary, foreign and unique keys Must know
Indexes Must know
Normalization (1NF–3NF) Must know
Subqueries and CTEs Must know
Window functions Good to know
ACID and transactions Must know
Common SQL interview queries Must know
MySQL vs PostgreSQL Must know
Connecting Python to databases Must know
SQL injection and parameterized queries Must know

## 2. SQL fundamentals

Must know
SQL stands for Structured Query Language.

It is used to communicate with relational databases.

Common relational databases include:

- PostgreSQL
- MySQL
- Microsoft SQL Server
- Oracle Database
  Imagine a finance database containing these tables.

```
Table 1: Customers
customer_id	customer_name	city
1	ABC Ltd	Mumbai
2	XYZ Ltd	Pune
3	PQR Ltd	Delhi
4	LMN Ltd	Mumbai

Table 2: Invoices
invoice_id	customer_id	amount	status
101	1	5000	Paid
102	2	7000	Pending
103	1	3000	Pending
104	3	9000	Paid
```

Example SQL query:
SELECT \*
FROM invoices;

This retrieves all columns and rows from the invoices table.
Select specific columns:
SELECT invoice_id, amount
FROM invoices;

Filter records:
SELECT \*
FROM invoices
WHERE status = 'Pending';

Sort records:
SELECT \*
FROM invoices
ORDER BY amount DESC;

Limit results:
SELECT \*
FROM invoices
LIMIT 2;

_LIMIT_ is supported in both PostgreSQL and MySQL.

Common SQL commands

Command Purpose
SELECT Retrieve data
INSERT Add records
UPDATE Modify records
DELETE Delete records
CREATE Create database objects
ALTER Modify database structures
DROP Delete database objects
TRUNCATE Remove all rows from a table

"SQL is a language used to interact with relational databases. I use SELECT to retrieve data, INSERT to add records, UPDATE to modify records and DELETE to remove records. I've worked with PostgreSQL and understand how relational tables, queries and relationships work."

## 3. SQL JOINs

Must know – extremely important
JOINs are among the most commonly asked SQL interview topics.

A JOIN combines data from multiple tables based on a related column.

Imagine these two tables.

```
Customers
customer_id	name
1	ABC Ltd
2	XYZ Ltd
3	PQR Ltd
4	LMN Ltd

Invoices
invoice_id	customer_id	amount
101	1	5000
102	2	7000
103	1	3000
104	5	2000
```

Notice:

- Customer 3 and 4 have no invoices.
- Invoice 104 references customer 5, which is not present in the customer table.

### 3.1 INNER JOIN

Returns only matching records from both tables.

```
SELECT
    customers.name,
    invoices.invoice_id,
    invoices.amount
FROM customers
INNER JOIN invoices
ON customers.customer_id = invoices.customer_id;
```

Expected result:
name invoice_id amount
ABC Ltd 101 5000
XYZ Ltd 102 7000
ABC Ltd 103 3000

### 3.2 LEFT JOIN

Returns all records from the left table and matching records from the right table.
If no match exists, the right-side columns contain NULL.

```
SELECT
    customers.name,
    invoices.invoice_id,
    invoices.amount
FROM customers
LEFT JOIN invoices
ON customers.customer_id = invoices.customer_id;
```

Expected result:
name invoice_id amount
ABC Ltd 101 5000
ABC Ltd 103 3000
XYZ Ltd 102 7000
PQR Ltd NULL NULL
LMN Ltd NULL NULL

Business example: Find all customers, including those who haven't received an invoice.
This is especially useful for identifying missing records.

### 3.3 RIGHT JOIN

Returns all records from the right table and matching records from the left table.

```
SELECT
    customers.name,
    invoices.invoice_id,
    invoices.amount

FROM customers
RIGHT JOIN invoices
ON customers.customer_id = invoices.customer_id;
```

Expected result:
name invoice_id amount
ABC Ltd 101 5000
XYZ Ltd 102 7000
ABC Ltd 103 3000
NULL 104 2000

Business example: Find every invoice, even if the corresponding customer record is missing.

### 3.4 FULL OUTER JOIN

Returns all records from both tables

```
SELECT
    customers.name,
    invoices.invoice_id.
    invoices.amount

FROM customers
FULL OUTER JOIN invoices
ON customers.customer_id = invoices.customer_id
```

Expected result:
name invoice_id amount
ABC Ltd 101 5000
ABC Ltd 103 3000
XYZ Ltd 102 7000
PQR Ltd NULL NULL
LMN Ltd NULL NULL
NULL 104 2000

Important: PostgreSQL supports FULL OUTER JOIN directly. MySQL does not support it directly; you can emulate it using LEFT JOIN and RIGHT JOIN with UNION.

JOIN comparison
JOIN What it returns
INNER Matching rows only
LEFT All left + matching right
RIGHT All right + matching left
FULL All rows from both sides

"JOINs combine data from related tables. INNER JOIN returns only matching records, LEFT JOIN returns all records from the left table, RIGHT JOIN returns all records from the right table, and FULL OUTER JOIN returns all records from both tables. In finance automation, I could use joins to connect customer invoices with payment records."

## 4. WHERE vs GROUP BY vs HAVING

These three concepts are often tested together.

Imagine this invoice table:
invoice_id vendor amount
101 ABC 5000
102 XYZ 7000
103 ABC 3000
104 XYZ 2000
105 PQR 9000

### 4.1 WHERE

Filters individual rows before grouping.

```
SELECT*
FROM invoices
WHERE amount > 4000;
```

Only invoices above ₹4,000 are returned.

### 4.2 GROUP BY

Groups rows based on a common column

```
SELECT
    vendor,
    SUM(amount) AS total_amount
FROM vendor
GROUP BY vendor;
```

Result:
vendor total_amount
ABC 8000
XYZ 9000
PQR 9000
This calculates total invoice amounts per vendor.

### 4.3 HAVING

Filters grouped results after aggregation

```
SELECT
    vendor,
    SUM(amount) AS total_amount
FROM invoice
GROUP BY vendor
HAVING SUM(amount) > 8000;
```

Result:
vendor total_amount
ABC 8000
XYZ 9000
PQR 9000
This calculates total invoice amounts per vendor.

WHERE vs HAVING
WHERE | HAVING
Filters individual rows | Filters groups
Applied before grouping | Applied after grouping
Usually used with normal columns | Commonly used with aggregate conditions

You can combine them:

```
SELECT
    vendor
    SUM(amount) AS total
FROM invoices
WHERE amount >= 3000
GROUP BY vendor
HAVING SUM(amount) > 5000;
```

First, individual invoices below ₹3,000 are excluded. Then the remaining invoices are grouped by vendor. Finally, only vendors with totals above ₹5,000 remain.

"WHERE filters individual rows before aggregation, while HAVING filters grouped results after GROUP BY. For example, I can use WHERE to select invoices above ₹1,000 and HAVING to identify vendors whose total invoice value exceeds ₹10,000."

### 5. Primary keys, foreign keys and unique keys

These are fundamental database concepts.

## 5.1 Primary key

A primary key uniquely identifies every record in a table.
Example:

```
CREATE TABLE customers (
    customer_id INT PRIMARY KEY,
    name VARCHAR(100)
);
```

You cannot have duplicate or NULL primary key values.

## 5.2 Foreign key

A foreign key establishes a relationship between two tables

```
CREATE TABLE invoices (
    invoice_id INT PRIMARY KEY,
    customer_id INT,
    amount DECIMAL(10,2),

    FOREIGN KEY (customer_id)
    REFERENCES customers(customer_id)
);
```

Here, _customer_id_ references the customers table.

This helps maintain referential integrity.

## 5.3 Unique Key

A UNIQUE constraint ensures that values in a column or combination of columns are unique

```
CREATE TABLE employees (
    employee_id INT PRIMARY KEY,
    email VARCHAR(100) UNIQUE
)
```

This prevents duplicate email addresses.

Comparison
Feature| Primary key | Foreign key | Unique
Identifies a row | Yes | No | Can uniquely identify
Allows duplicates | No | Yes, unless separately constrained | No
Allows NULL | No | Depends on definition | DB-dependent details
Purpose | Unique identification | Table relationship | Uniqueness constraint

"A primary key uniquely identifies a record, a foreign key connects related tables and maintains referential integrity, and a unique constraint prevents duplicate values. For example, invoice_id could be a primary key, while customer_id in the invoice table could be a foreign key referencing customers."

## 6. Database indexes

Must know
Imagine a database contains 5 million invoice records.

You run:
SELECT \*
FROM invoices
WHERE invoice_id = 500001;

Without an appropriate index, the database might need to scan many rows to find the record.
An index is a data structure that helps the database find records more efficiently.
Think of it like the index at the back of a textbook. Instead of reading every page, you can jump to the relevant page.

Creating an index
_CREATE INDEX idx_invoice_id_
_ON invoices(invoice_id);_
Now queries filtering on _invoice_id_ may become faster

Types worth knowing

- Single-column index: Index on one column.
- Composite index: Index on multiple columns.
- Unique index: Enforces uniqueness while supporting indexed lookup.

Advantages and disadvantages
Advantages Disadvantages
Faster data retrieval | Requires additional storage
Helps filtering and joining | Can slow INSERT/UPDATE/DELETE
Useful for large tables | Needs maintenance

## 7. Database normalization – 1NF, 2NF, 3NF

Normalization is the process of organizing database tables to reduce redundancy and improve data integrity.

Imagine this poorly designed table:
invoice_id vendor_name vendor_phone item1 item2
101 ABC Ltd 9876543210 Laptop Mouse
102 ABC Ltd 9876543210 Keyboard Monitor

Problems:

- Vendor information is repeated.
- Multiple items are stored in separate columns.
- Updating vendor information requires multiple changes.
  Let's understand the normal forms.

### 7.1 First Normal Form (1NF)

Every column should contain atomic values, and each row should represent a record without repeating groups.

Bad:
invoice_id items
101 Laptop, Mouse
102 Keyboard, Monitor

Better:
Better:
invoice_id item
101 Laptop
101 Mouse
102 Keyboard
102 Monitor

Each cell contains one value.

### 7.2 Second Normal Form (2NF)

A table must:

1. Already satisfy 1NF.
2. Have no partial dependency of a non-key attribute on part of a candidate key.
   This is particularly relevant when a table has a composite primary key.

Example:

Suppose:

(invoice_id, product_id) is the composite key.
invoice_id product_id product_name quantity
101 1 Laptop 2
101 2 Mouse 5

Here, product_name depends only on product_id, not on the entire composite key.

We can separate product information into a Products table.

Products
product_id product_name
1 Laptop
2 Mouse

Invoice_Items
invoice_id product_id quantity
101 1 2
101 2 5

Now partial dependency is removed.

### 7.3 Third Normal Form (3NF)

A table must:

1. Already satisfy 2NF.
2. Have no transitive dependency of non-key attributes on the key.
   Example:
   employee_id employee_name department_id department_name
   1 Aarav 10 Finance
   2 Rohan 10 Finance
   3 Priya 20 HR

Here:

- employee_id determines department_id.
- department_id determines department_name.
  So department information should be separated.

Employees
employee_id employee_name department_id
1 Aarav 10
2 Rohan 10
3 Priya 20

Departments
department_id department_name
10 Finance
20 HR

Quick comparison
Normal form Main rule
1NF Atomic values; no repeating groups
2NF 1NF + no partial dependencies
3NF 2NF + no transitive dependencies

"Normalization organizes database tables to reduce duplicate data and improve consistency. First normal form requires atomic values, second normal form removes partial dependencies, and third normal form removes transitive dependencies. For example, vendor details can be maintained in a separate Vendors table instead of repeating them in every invoice record."

## 8. ACID properties and transactions

Must know
This is particularly important in financial systems.

Imagine a bank transfer of ₹5,000 from Account A to Account B.

Two operations must happen:

1. Deduct ₹5,000 from Account A.
2. Add ₹5,000 to Account B.
   What if the first succeeds but the second fails?

The database must not leave the system in an inconsistent state.

This is where transactions and ACID properties matter.

### 8.1 ACID

A Atomicity
All operations in a transaction succeed together or are rolled back together.

C Consistency
A transaction takes the database from one valid state to another while maintaining constraints.

I Isolation
Concurrent transactions should not interfere in ways that violate the chosen isolation guarantees.

D Durability
Once committed, changes persist even after a system failure, subject to the database's durability guarantees.

### 8.2 COMMIT and ROLLBACK

Ex:

```
BEGIN;

UPDATE accounts
SET balance = balance - 5000
WHERE account_id = 1;

UPDATE accounts
SET balance = balance + 5000
WHERE account_id = 2;

COMMIT;
```

if something goes wrong before committing;
_ROLLBACK;_

This cancels the transaction's uncommitted changes.

"ACID stands for Atomicity, Consistency, Isolation and Durability. These properties help ensure reliable database transactions. For example, during a bank transfer, both debit and credit operations should succeed together. If one fails, the transaction should be rolled back to prevent inconsistent balances."

## 9. Common SQL interview queries

Must know – practice these
These are particularly useful for fresher SQL interviews.
Q1. Find the second-highest salary
SELECT MAX(salary)
FROM employees
WHERE salary < (
SELECT MAX(salary)
FROM employees
);

How it works:

1. Inner query finds the highest salary.
2. Outer query finds the maximum salary below it.
   This returns the second-highest distinct salary.

Alternative using DENSE_RANK:
WITH ranked AS (
SELECT
salary,
DENSE_RANK() OVER (
ORDER BY salary DESC
) AS rnk
FROM employees
)

SELECT DISTINCT salary
FROM ranked
WHERE rnk = 2;

Q2. Find duplicate records
Imagine duplicate invoices caused by repeated uploads.
SELECT
invoice_id,
COUNT(_) AS count
FROM invoices
GROUP BY invoice_id
HAVING COUNT(_) > 1;

This identifies invoice IDs appearing more than once.
Q3. Total sales per customer
SELECT
customer_id,
SUM(amount) AS total_sales
FROM invoices
GROUP BY customer_id;

This calculates each customer's total invoice amount.
Q4. Find customers without invoices
SELECT customers.\*
FROM customers
LEFT JOIN invoices
ON customers.customer_id = invoices.customer_id
WHERE invoices.invoice_id IS NULL;

This is an important LEFT JOIN use case.
Q5. Find the top three highest-paid employees
SELECT \*
FROM employees
ORDER BY salary DESC
LIMIT 3;

This returns the top three rows, not necessarily the top three distinct salary levels.
Q6. Find the top two employees per department
WITH ranked AS (

    SELECT
        employee,
        department,
        salary,

        ROW_NUMBER() OVER (
            PARTITION BY department
            ORDER BY salary DESC
        ) AS rn

    FROM employees

)

SELECT \*
FROM ranked
WHERE rn <= 2;

This gives the top two employees per department.
Q7. Calculate a running total
SELECT
payment_date,
amount,

    SUM(amount) OVER (
        ORDER BY payment_date
        ROWS BETWEEN UNBOUNDED PRECEDING
        AND CURRENT ROW
    ) AS running_total

FROM payments;

Q8. Find invoices with amounts above the average
SELECT \*
FROM invoices
WHERE amount > (
SELECT AVG(amount)
FROM invoices
);
