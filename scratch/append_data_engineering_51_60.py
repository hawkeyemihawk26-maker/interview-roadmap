import json
import os

filepath = 'c:/projects/roadmap/scratch/data_engineering_100.json'

with open(filepath, 'r') as f:
    data = json.load(f)

new_questions = [
    {
        "id": "data-engineering-51",
        "question": "What is a Window Function in SQL? Give an example.",
        "answer": """A **Window Function** performs a calculation across a set of table rows that are somehow related to the current row. Unlike normal aggregate functions, window functions do not group rows into a single output row; the rows retain their separate identities.

### Key Syntax
```sql
FUNCTION_NAME() OVER (
    PARTITION BY column_name
    ORDER BY column_name
)
```
- **PARTITION BY**: Divides rows into groups or partitions (like `GROUP BY`).
- **ORDER BY**: Specifies the order of rows within the partition.

### Example
Suppose we want to find the running total of sales for each employee.

```sql
SELECT 
    employee_id,
    sale_date,
    sale_amount,
    SUM(sale_amount) OVER (PARTITION BY employee_id ORDER BY sale_date) AS running_total
FROM sales;
```

### Common Window Functions
- **Aggregate**: `SUM()`, `AVG()`, `COUNT()`.
- **Ranking**: `ROW_NUMBER()`, `RANK()`, `DENSE_RANK()`.
- **Value**: `LEAD()` (get next row value), `LAG()` (get previous row value).""",
        "difficulty": "Medium",
        "tags": ["SQL", "Window Functions"]
    },
    {
        "id": "data-engineering-52",
        "question": "Explain the difference between INNER JOIN, LEFT JOIN, RIGHT JOIN, and FULL OUTER JOIN.",
        "answer": """Joins combine rows from two or more tables based on a related column.

Assume Table A (Left) and Table B (Right).

### 1. INNER JOIN
Returns records that have matching values in both tables.
- **Result**: Only the intersection.

### 2. LEFT (OUTER) JOIN
Returns all records from the left table, and the matched records from the right table. If no match, right side results are `NULL`.
- **Result**: All of Table A + matching parts of Table B.

### 3. RIGHT (OUTER) JOIN
Returns all records from the right table, and the matched records from the left table. If no match, left side results are `NULL`.
- **Result**: All of Table B + matching parts of Table A.

### 4. FULL (OUTER) JOIN
Returns all records when there is a match in either left or right table.
- **Result**: Everything from both tables, filled with `NULL` where there is no match.

### Visual Guide

```mermaid
graph TD
    subgraph INNER JOIN
        direction LR
        A1((A)) --- B1((B))
        style A1 fill:#3b82f6,color:#fff
        style B1 fill:#3b82f6,color:#fff
    end
    
    subgraph LEFT JOIN
        direction LR
        A2((A)) --- B2((B))
        style A2 fill:#10b981,color:#fff
        style B2 fill:#fff,color:#000
    end
```""",
        "difficulty": "Easy",
        "tags": ["SQL", "Joins"]
    },
    {
        "id": "data-engineering-53",
        "question": "What is a subquery and a CTE (Common Table Expression)? Compare them.",
        "answer": """Both are used to write complex queries by breaking them down, but they differ in readability and reuse.

### 1. Subquery
A query nested inside another query.
- **Example**:
  ```sql
  SELECT name FROM employees 
  WHERE department_id IN (SELECT id FROM departments WHERE region = 'US');
  ```
- **Pros**: Good for simple filters.
- **Cons**: Can become hard to read if deeply nested. Cannot be referenced multiple times easily.

### 2. CTE (Common Table Expression)
A temporary result set defined using the `WITH` clause.
- **Example**:
  ```sql
  WITH US_Depts AS (
      SELECT id FROM departments WHERE region = 'US'
  )
  SELECT name FROM employees 
  WHERE department_id IN (SELECT id FROM US_Depts);
  ```
- **Pros**: Highly readable, can be referenced multiple times in the main query, supports recursion.
- **Cons**: Performance is usually the same as subqueries (depends on the DB optimizer).

### Summary
- **Subquery**: Inline, good for simple logic.
- **CTE**: Defined at the top, excellent for readability and complex queries.""",
        "difficulty": "Easy",
        "tags": ["SQL", "Subquery", "CTE"]
    },
    {
        "id": "data-engineering-54",
        "question": "Explain how Database Indexing works using B-Trees.",
        "answer": """Most relational databases use a **B-Tree (Balanced Tree)** structure for indexing.

### How a B-Tree works
Instead of scanning the whole table row by row (O(N)), a B-Tree organizes data in a tree structure where nodes contain keys and pointers to child nodes or data rows.
- **Root Node**: The starting point.
- **Internal Nodes**: Guide the search to the correct leaf node.
- **Leaf Nodes**: Contain the actual keys and pointers to the row on disk.

### Search Process
To find a key (e.g., `id = 5`):
1. Start at the root.
2. If 5 is less than the root key, go left. If greater, go right.
3. Repeat at the next node until you reach the leaf node.
4. This takes **O(Log N)** time, which is extremely fast.

### Why is it used?
- Keeps data sorted.
- Allows fast lookups, range queries, and sorting.""",
        "difficulty": "Hard",
        "tags": ["Database", "Indexing", "B-Tree"]
    },
    {
        "id": "data-engineering-55",
        "question": "Difference between Clustered and Non-Clustered Indexes?",
        "answer": """Indexes improve query performance, but they are stored differently.

### 1. Clustered Index
- **Concept**: Defines the physical order in which data is stored on disk.
- **Number**: Only **one** per table (because you can only sort the physical rows in one way).
- **Storage**: The leaf nodes of a clustered index contain the actual data rows.
- **Default**: Usually the Primary Key automatically creates a clustered index.

### 2. Non-Clustered Index
- **Concept**: A separate structure from the data rows. It contains the indexed columns and a pointer (bookmark) to the actual data row.
- **Number**: Can have **multiple** per table.
- **Storage**: The leaf nodes contain pointers to the data rows, not the data itself.
- **Analogy**: The index at the back of a book. It points you to the page where the content is.

### Summary
- **Clustered**: The index *is* the data.
- **Non-Clustered**: The index points to the data.""",
        "difficulty": "Medium",
        "tags": ["Database", "Indexing"]
    },
    {
        "id": "data-engineering-56",
        "question": "What is Data Quality and how do you measure it?",
        "answer": """**Data Quality** measures how fit a dataset is to serve its specific purpose in business operations or decision-making.

### The 6 Dimensions of Data Quality

1. **Completeness**: Is all necessary data present? (e.g., No missing values in critical columns like `email`).
2. **Accuracy**: Is the data correct? (e.g., Is the date of birth a valid date in the past?).
3. **Consistency**: Does the data match across different systems? (e.g., A customer's address should be the same in Sales and Shipping).
4. **Timeliness**: Is the data available when needed? (e.g., Daily sales reports should be ready by 8 AM).
5. **Validity**: Does the data follow the defined format or rules? (e.g., Phone numbers should contain only digits).
6. **Uniqueness**: Are there duplicate records?

### How to measure it?
- Use tools like **Great Expectations**, **Soda**, or custom SQL scripts to run checks on data before and after ETL processes.""",
        "difficulty": "Medium",
        "tags": ["Data Quality", "Governance"]
    },
    {
        "id": "data-engineering-57",
        "question": "Explain the concept of Data Profiling.",
        "answer": """**Data Profiling** is the process of examining data available in an existing data source and collecting statistics or informative summaries about that data.

### What do you look for?
1. **Frequencies**: How often does a specific value appear?
2. **Null counts**: How many missing values are in a column?
3. **Value distributions**: Min, Max, Average, Median, Standard Deviation.
4. **Data types**: Are there mixed types in a column (e.g., strings in an integer column)?
5. **Patterns**: Do values follow expected patterns (e.g., regex for emails)?

### Why do it?
- To understand the quality of data before building a pipeline.
- To discover unknown relationships between tables.
- To identify edge cases that might break your code.""",
        "difficulty": "Easy",
        "tags": ["Data Profiling", "Governance"]
    },
    {
        "id": "data-engineering-58",
        "question": "What is a Deadlock in databases and how is it resolved?",
        "answer": """A **Deadlock** is a situation where two or more transactions are waiting for each other to release locks, causing both to be stuck indefinitely.

### Example
1. Transaction A locks Row 1.
2. Transaction B locks Row 2.
3. Transaction A tries to lock Row 2 (waits for B).
4. Transaction B tries to lock Row 1 (waits for A).
- **Result**: Neither can proceed.

### How databases resolve it
Most modern relational databases have a **Deadlock Detector**.
1. It automatically detects the circular wait.
2. It chooses one transaction as the "victim" and aborts it (rolls it back).
3. This releases its locks, allowing the other transaction to complete.
4. The application must be programmed to handle the aborted transaction and retry it.

### How to prevent it?
- Access tables in the same order in all transactions.
- Keep transactions short and avoid user interaction inside them.""",
        "difficulty": "Medium",
        "tags": ["Database", "Transactions", "Deadlock"]
    },
    {
        "id": "data-engineering-59",
        "question": "Explain Optimistic vs Pessimistic Concurrency Control.",
        "answer": """How databases handle concurrent access to the same data without conflicts.

### 1. Pessimistic Concurrency Control
- **Concept**: Assumes conflicts will happen. It locks data when a transaction starts reading or writing it.
- **How**: Using locks (Read locks, Write locks).
- **Pros**: Safe, guarantees consistency.
- **Cons**: Can cause deadlocks and reduces concurrency (other transactions must wait).
- **Best for**: High conflict environments (e.g., financial systems).

### 2. Optimistic Concurrency Control (OCC)
- **Concept**: Assumes conflicts are rare. It does not lock data during reads or writes.
- **How**: When committing, it checks if another transaction has modified the data in the meantime (using a version number or timestamp). If yes, the transaction fails and must be retried.
- **Pros**: High concurrency, no deadlocks.
- **Cons**: High overhead if conflicts actually happen often (many retries).
- **Best for**: Low conflict environments (e.g., web applications).""",
        "difficulty": "Hard",
        "tags": ["Database", "Concurrency"]
    },
    {
        "id": "data-engineering-60",
        "question": "What are Transaction Isolation Levels in databases?",
        "answer": """Isolation levels define how transaction integrity is visible to other transactions. They prevent specific phenomena:
- **Dirty Read**: Reading uncommitted data.
- **Non-Repeatable Read**: Reading the same row twice and getting different data.
- **Phantom Read**: Running a query twice and getting different sets of rows.

### The 4 Standard Isolation Levels

1. **Read Uncommitted**:
   - Lowest level. Allows dirty reads.
   - **Pros**: Fast.
   - **Cons**: Dangerous.

2. **Read Committed**:
   - Only reads committed data. Prevents dirty reads.
   - Default for many DBs (like Postgres).

3. **Repeatable Read**:
   - Ensures that if a transaction reads a row, it will see the same data if it reads it again. Prevents non-repeatable reads.
   - Default for MySQL (InnoDB).

4. **Serializable**:
   - Highest level. Transactions are executed as if they were running sequentially one after the other. Prevents all phenomena.
   - **Cons**: Slowest, causes many serialization failures.""",
        "difficulty": "Hard",
        "tags": ["Database", "Transactions", "Isolation Levels"]
    }
]

data.extend(new_questions)

with open(filepath, 'w') as f:
    json.dump(data, f, indent=2)

print(f"Successfully appended {len(new_questions)} questions to {filepath}")
