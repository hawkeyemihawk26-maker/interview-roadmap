import json
import os

filepath = 'c:/projects/roadmap/scratch/data_engineering_100.json'

with open(filepath, 'r') as f:
    data = json.load(f)

new_questions = [
    {
        "id": "data-engineering-31",
        "question": "What is a Bridge Table in Data Modeling and when is it used?",
        "answer": """In dimensional modeling (Kimball), a **Bridge Table** is used to resolve a many-to-many relationship between a fact table and a dimension table, or between two dimensions.

### The Problem
Normally, a fact table has a one-to-many relationship with dimension tables (e.g., one sale belongs to one customer). But what if a sale belongs to *multiple* salespeople, or an account has *multiple* owners?

### The Solution: Bridge Table
A bridge table sits between the fact and the dimension to handle the many-to-many relationship. It often includes a weighting factor to allocate measurements correctly.

### Example
Suppose an account can have multiple owners.
- **Fact Table**: `Fact_Account_Balance`
- **Bridge Table**: `Bridge_Account_Owner` (contains `account_id`, `owner_id`, and `weight_factor` e.g., 0.5 if split equally).
- **Dimension Table**: `Dim_Owner`

### When to use?
- Multi-valued dimensions (e.g., an author having multiple books, or a patient having multiple diagnoses).
- Ragged hierarchies.""",
        "difficulty": "Hard",
        "tags": ["Data Modeling", "Bridge Table"]
    },
    {
        "id": "data-engineering-32",
        "question": "What is the difference between a Junk Dimension and a Degenerate Dimension?",
        "answer": """Both are special types of dimensions in Kimball's methodology used to handle specific data modeling challenges.

### 1. Junk Dimension
A single dimension table created by combining several small, unrelated low-cardinality flags and indicators (like `is_active`, `payment_method`, `shipping_type`) rather than creating a separate dimension table for each.
- **Purpose**: Reduces the number of foreign keys in the fact table and keeps the schema clean.
- **Example**: A table with columns `payment_type` (Cash/Card) and `order_status` (Pending/Complete). It will have at most 4 rows representing all combinations.

### 2. Degenerate Dimension
A dimension attribute that is stored directly in the fact table instead of a separate dimension table. This happens when the attribute has no other descriptive columns.
- **Purpose**: Saves space and avoids unnecessary joins for high-cardinality attributes.
- **Example**: `order_number`, `invoice_number`. You need them in the fact table to group items by order, but creating a separate `Dim_Order` table with just the order number is redundant.

### Summary
- **Junk**: Combines many small flags into one table.
- **Degenerate**: Leaves a standalone identifier in the fact table.""",
        "difficulty": "Medium",
        "tags": ["Data Modeling", "Dimensions"]
    },
    {
        "id": "data-engineering-33",
        "question": "What is a Conformed Dimension and why is it important?",
        "answer": """A **Conformed Dimension** is a dimension that has exactly the same meaning and content regardless of which fact table it is joined to.

### Why is it important?
- **Consistency**: Ensures that a "Customer" or "Date" means the same thing across the Sales, Marketing, and Finance departments.
- **Integration**: Allows you to perform drill-across queries (combining data from two different fact tables based on a shared dimension). Without conformed dimensions, you cannot integrate data across the enterprise.

### Examples
- **Date Dimension**: Standardized across the whole company.
- **Product Dimension**: Used by both inventory and sales fact tables.

### Rule
If two dimension tables share the same natural key but have different attributes, they must be made into a single conformed dimension or at least a strict subset of one another.""",
        "difficulty": "Medium",
        "tags": ["Data Modeling", "Dimensions"]
    },
    {
        "id": "data-engineering-34",
        "question": "Explain Big O notation in the context of data processing.",
        "answer": """Big O notation describes the performance or complexity of an algorithm as the input size grows. In Data Engineering, it helps us understand how pipelines scale with data volume.

### Common Time Complexities

1. **O(1) - Constant Time**:
   - Time taken is independent of data size.
   - **Example**: Looking up a value in a hash map or Redis by key.

2. **O(N) - Linear Time**:
   - Time grows proportionally to data size.
   - **Example**: Scanning a full table without an index (Full Table Scan).

3. **O(Log N) - Logarithmic Time**:
   - Time grows slowly as data increases.
   - **Example**: Finding a record using a B-Tree index in a relational database.

4. **O(N^2) - Quadratic Time**:
   - Time grows with the square of the data size. Danger zone for big data.
   - **Example**: Nested loop joins without proper indexes or broadcast mechanisms.

### Why it matters
A query that works fine on 1,000 rows might crash or take hours on 1,000,000 rows if its complexity is O(N^2). Understanding Big O helps in choosing the right join strategies and indexing.""",
        "difficulty": "Medium",
        "tags": ["Algorithms", "Big O"]
    },
    {
        "id": "data-engineering-35",
        "question": "How do you optimize slow SQL queries?",
        "answer": """Query optimization is a core skill for Data Engineers. Here are the main strategies:

### 1. Analyze the Execution Plan
- Use `EXPLAIN` or `EXPLAIN ANALYZE` to see how the database executes the query.
- Look for **Full Table Scans** on large tables and high-cost operators.

### 2. Proper Indexing
- Create indexes on columns used in `WHERE` clauses, `JOIN` conditions, and `ORDER BY` clauses.
- Avoid over-indexing as it slows down inserts and updates.

### 3. Avoid SELECT *
- Only select the columns you need. This reduces I/O and network transfer.

### 4. Partitioning
- Split large tables into smaller physical parts based on a column (e.g., `date`). This allows the database to scan only the relevant partitions (Partition Pruning).

### 5. Join Optimization
- Join on indexed columns.
- Filter data *before* joining to reduce the dataset size.
- Ensure the smaller table is on the correct side of the join depending on the DB engine.

### 6. Avoid Functions in WHERE Clauses
- Instead of `WHERE YEAR(date_col) = 2023`, use `WHERE date_col >= '2023-01-01' AND date_col <= '2023-12-31'`. The former prevents the database from using an index on `date_col`.""",
        "difficulty": "Medium",
        "tags": ["SQL", "Optimization"]
    },
    {
        "id": "data-engineering-36",
        "question": "What is the difference between a View and a Materialized View?",
        "answer": """Both are used to save a query as a virtual table, but they operate differently under the hood.

### 1. View (Virtual View)
- **Concept**: A saved SQL query. It does not store data on disk.
- **Execution**: Every time you query the view, the database runs the underlying query.
- **Pros**: Always shows the most up-to-date data. Uses no extra storage.
- **Cons**: Slow if the underlying query is complex and run frequently.

### 2. Materialized View
- **Concept**: A saved SQL query whose result is physically stored on disk.
- **Execution**: When you query it, the database reads the pre-computed results directly.
- **Pros**: Extremely fast for complex aggregations or joins.
- **Cons**: Data can become stale. Requires a manual or automatic refresh strategy. Uses storage space.

### Summary
- **View**: Real-time data, computes on the fly.
- **Materialized View**: Cached data, pre-computed for speed.""",
        "difficulty": "Easy",
        "tags": ["SQL", "Views"]
    },
    {
        "id": "data-engineering-37",
        "question": "Difference between Data Partitioning and Sharding?",
        "answer": """Both are techniques to split large datasets to improve performance and manageability, but they happen at different levels.

### 1. Partitioning (Local)
- **Concept**: Splitting a large table into smaller, more manageable pieces (partitions) within the **same database instance**.
- **Example**: Partitioning a `Sales` table by `Year`. Data for 2022 and 2023 are stored in separate physical files on the same server.
- **Purpose**: Improves query performance (by scanning fewer files) and maintenance.

### 2. Sharding (Distributed)
- **Concept**: Distributing data across **multiple database instances** (servers). Each shard is a standalone database that holds a subset of the data.
- **Example**: Sharding a user database by `user_id`. Users 1-1000 go to Server A, and 1001-2000 go to Server B.
- **Purpose**: Horizontal scaling. Handles massive data volumes and request loads that a single server cannot.

### Summary
- **Partitioning**: Split on the *same* server.
- **Sharding**: Split across *different* servers.""",
        "difficulty": "Medium",
        "tags": ["Database", "Architecture", "Scaling"]
    },
    {
        "id": "data-engineering-38",
        "question": "What is a Bloom Filter and how is it used in Big Data?",
        "answer": """A **Bloom Filter** is a space-efficient probabilistic data structure used to test whether an element is a member of a set.

### Key Characteristics
- **False Positives**: It might tell you an element is in the set when it is not.
- **False Negatives**: It will never tell you an element is not in the set when it is. (If it says No, it is definitely No).
- **Space**: Uses very little memory compared to storing the actual elements.

### How it is used in Big Data
1. **Skipping Files in Data Lakes**: Spark and Parquet use Bloom Filters to quickly check if a row group contains a specific value (e.g., a specific `user_id`) without reading the actual data. If the filter says "No", Spark skips reading that entire block.
2. **Database Lookups**: Cassandra uses Bloom filters to avoid reading from disk if the row key definitely does not exist in the SSTable.

### Summary
It is a fast, memory-saving "gatekeeper" that says either "Definitely No" or "Maybe Yes".""",
        "difficulty": "Hard",
        "tags": ["Algorithms", "Big Data", "Optimization"]
    },
    {
        "id": "data-engineering-39",
        "question": "Explain Consistent Hashing and its use in distributed databases.",
        "answer": """**Consistent Hashing** is a technique used in distributed systems to distribute data across nodes in a way that minimizes data movement when nodes are added or removed.

### The Problem with standard hashing (`hash(key) % N`)
If you have `N` nodes and you add a new node (`N+1`), the result of the modulo operation changes for almost all keys. This requires remapping and moving almost all data across the cluster, which is highly disruptive.

### Consistent Hashing Solution
- Imagine the hash output range as a circle (the "ring").
- Both data keys and nodes are hashed onto this ring.
- A key is assigned to the first node that appears clockwise from its position on the ring.
- **Adding/Removing a Node**: Only the keys between the new node and its counter-clockwise neighbor need to be moved. On average, only `Total_Keys / N` keys are moved.

### Use Cases
- Distributed NoSQL databases like **Cassandra** and **DynamoDB**.
- Distributed caching systems like **Memcached**.""",
        "difficulty": "Hard",
        "tags": ["Architecture", "Distributed Systems"]
    },
    {
        "id": "data-engineering-40",
        "question": "Compare Lambda Architecture vs Kappa Architecture.",
        "answer": """These are two popular architectural patterns for handling big data workloads that involve both batch and real-time processing.

### 1. Lambda Architecture
Maintains two separate pipelines for processing data: a Batch layer and a Speed (Real-time) layer.
- **Batch Layer**: Processes all data in large batches. High latency, high accuracy.
- **Speed Layer**: Processes new data in real-time. Low latency, might be less accurate or missing late-arriving data.
- **Serving Layer**: Merges results from both layers to answer queries.
- **Cons**: You have to maintain two separate codebases for batch and streaming (code duplication).

### 2. Kappa Architecture
Removes the batch layer and treats everything as a stream.
- **Concept**: A single streaming pipeline handles both real-time data and historical data (by replaying the stream from a log like Kafka).
- **Pros**: Single codebase to maintain.
- **Cons**: Requires a highly capable streaming engine and storage that can replay large volumes of data quickly.

### Architecture Diagram

```mermaid
graph TD
    subgraph Lambda
        S1[Source] --> BL[Batch Layer]
        S1 --> SL[Speed Layer]
        BL --> DW[(Data Warehouse)]
        SL --> RD[(Redis)]
        DW --> Serv[Serving Layer]
        RD --> Serv
    end
    
    subgraph Kappa
        S2[Source] --> K[Kafka / Stream]
        K --> SE[Stream Engine]
        SE --> DL[(Lakehouse / DB)]
    end
```""",
        "difficulty": "Hard",
        "tags": ["Architecture", "Lambda", "Kappa"]
    }
]

data.extend(new_questions)

with open(filepath, 'w') as f:
    json.dump(data, f, indent=2)

print(f"Successfully appended {len(new_questions)} questions to {filepath}")
