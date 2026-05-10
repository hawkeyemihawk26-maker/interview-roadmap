import json
import os

filepath = 'c:/projects/roadmap/scratch/data_engineering_100.json'

with open(filepath, 'r') as f:
    data = json.load(f)

new_questions = [
    {
        "id": "data-engineering-61",
        "question": "What is the difference between a Data Warehouse and a Data Mart?",
        "answer": """Both are used for storing data for analysis, but they differ in scope and audience.

### 1. Data Warehouse (DW)
- **Concept**: A centralized repository that integrates data from multiple disparate sources across the entire enterprise.
- **Scope**: Enterprise-wide.
- **Data**: Detailed and summarized data.
- **Design**: Usually follows Inmon (normalized) or Kimball (dimensional) methodology.
- **Audience**: The entire organization.

### 2. Data Mart
- **Concept**: A subset of a Data Warehouse, focused on a specific business line or department (e.g., Sales, Finance, Marketing).
- **Scope**: Department-specific.
- **Data**: Summarized and tailored for specific use cases.
- **Design**: Usually highly de-normalized (star schema).
- **Audience**: Specific teams or departments.

### Summary
A Data Mart is a "mini data warehouse" tailored for a specific team, while a Data Warehouse serves the whole company.""",
        "difficulty": "Easy",
        "tags": ["Data Modeling", "Warehousing"]
    },
    {
        "id": "data-engineering-62",
        "question": "Compare Star Schema vs Snowflake Schema.",
        "answer": """These are two ways to organize tables in a dimensional model.

### 1. Star Schema
- **Concept**: A central fact table surrounded by dimension tables. Dimension tables are **not** normalized.
- **Structure**: Simple. Queries require fewer joins.
- **Pros**: Fast query performance, easy for users to understand.
- **Cons**: Data redundancy in dimensions (e.g., repeating city names for every customer in that city).

### 2. Snowflake Schema
- **Concept**: An extension of the Star Schema where dimension tables are normalized (split into multiple related tables).
- **Structure**: Complex. Looks like a snowflake.
- **Pros**: Saves storage space (less redundancy), easier to maintain data integrity in dimensions.
- **Cons**: Slower query performance due to more joins.

### Summary
- **Star Schema**: Denormalized dimensions. Fast reads.
- **Snowflake Schema**: Normalized dimensions. Saves space.""",
        "difficulty": "Easy",
        "tags": ["Data Modeling", "Schema"]
    },
    {
        "id": "data-engineering-63",
        "question": "Explain the difference between ETL and ELT.",
        "answer": """These are the two main patterns for moving data from source systems to a data warehouse.

### 1. ETL (Extract, Transform, Load)
- **Process**:
  1. **Extract** data from sources.
  2. **Transform** data (clean, aggregate, join) in a separate processing area (like Spark or Informatica).
  3. **Load** data into the target Data Warehouse.
- **Target**: Traditional on-premise data warehouses where storage and compute are expensive.
- **Pros**: Only clean, transformed data enters the warehouse. Saves warehouse storage.
- **Cons**: Slower to implement; any change in transformation requires re-running the whole pipeline.

### 2. ELT (Extract, Load, Transform)
- **Process**:
  1. **Extract** data from sources.
  2. **Load** data directly into the target Data Warehouse or Data Lake in its raw form.
  3. **Transform** data using the compute power of the Data Warehouse (using SQL, e.g., via dbt).
- **Target**: Modern Cloud Data Warehouses (Snowflake, BigQuery) where storage is cheap and compute is highly scalable.
- **Pros**: Fast loading, high flexibility (you can change transformations without reloading data).
- **Cons**: Requires powerful warehouse compute; raw data takes up storage.

### Summary
- **ETL**: Transform *before* loading.
- **ELT**: Transform *after* loading (Modern approach).""",
        "difficulty": "Medium",
        "tags": ["Pipelines", "ETL", "ELT"]
    },
    {
        "id": "data-engineering-64",
        "question": "What is a Slowly Changing Dimension (SCD)?",
        "answer": """A **Slowly Changing Dimension (SCD)** is a dimension table that contains data that changes slowly over time, rather than changing on a regular schedule.

### The Problem
Suppose a customer lives in New York but moves to California. How do we handle this in the `Customer` dimension table?
- If we just overwrite the address, historical sales in New York will now look like they happened in California.
- If we don't handle it, we lose data accuracy.

### Solution
SCD techniques define how to handle these changes to preserve history or update data based on business needs.

Common types are Type 1, Type 2, and Type 3 (detailed in the next question).""",
        "difficulty": "Medium",
        "tags": ["Data Modeling", "SCD"]
    },
    {
        "id": "data-engineering-65",
        "question": "Explain SCD Type 1, Type 2, and Type 3.",
        "answer": """These are the three most common ways to handle slowly changing dimensions.

### 1. SCD Type 1 (Overwrite)
- **Action**: Overwrite the old value with the new value.
- **History**: No history is kept.
- **Use Case**: Correcting errors (e.g., fixing a typo in a name).
- **Example**: Changing `City` from "NY" to "CA". Old sales will now show "CA".

### 2. SCD Type 2 (Add a New Row)
- **Action**: Add a new row for the new value and mark the old row as inactive (using effective dates or an `is_current` flag).
- **History**: Full history is preserved.
- **Use Case**: Tracking changes over time (e.g., customer moves). This is the most common type.
- **Example**:
  - Row 1: Customer A, City: NY, Active: False (2020-2022)
  - Row 2: Customer A, City: CA, Active: True (2022-Present)

### 3. SCD Type 3 (Add a New Column)
- **Action**: Add a column to store the previous value.
- **History**: Limited history (only the current and previous value).
- **Use Case**: When you only care about the immediate past change.
- **Example**: Table has `Current_City` and `Previous_City` columns.

### Summary
- **Type 1**: No history.
- **Type 2**: Full history (New row).
- **Type 3**: Limited history (New column).""",
        "difficulty": "Hard",
        "tags": ["Data Modeling", "SCD"]
    },
    {
        "id": "data-engineering-66",
        "question": "What is a Partitioned Table in BigQuery/Hive?",
        "answer": """A **Partitioned Table** is a table that is divided into segments, called partitions, that make it easier to manage and query your data.

### How it works
By dividing a large table into smaller partitions, you improve query performance and reduce costs by reducing the number of bytes read by a query.

### Common Partitioning Strategies
1. **Time-unit column**: Partition by a `DATE` or `TIMESTAMP` column (e.g., partition by day, month, or year).
2. **Ingestion time**: Partition based on when the data was loaded into the database.
3. **Integer range**: Partition by an integer column (e.g., `customer_id` ranges).

### Example in BigQuery
If you partition a table by `created_date` and run:
```sql
SELECT * FROM my_table WHERE created_date = '2023-01-01';
```
BigQuery only scans the data in the partition for `2023-01-01`, ignoring all other days. This saves money and time.

### Rule of Thumb
Use partitioning on columns that are frequently used in `WHERE` filters.""",
        "difficulty": "Easy",
        "tags": ["BigQuery", "Hive", "Partitioning"]
    },
    {
        "id": "data-engineering-67",
        "question": "What is Clustering in BigQuery and how does it differ from Partitioning?",
        "answer": """Both Partitioning and Clustering are used to organize data in BigQuery for performance and cost reduction, but they work differently.

### 1. Partitioning
- **Concept**: Divides the table into physical segments based on a column (usually a date).
- **Limits**: Maximum of 4000 partitions per table in BigQuery.
- **Best for**: Columns with low cardinality or time-series data.

### 2. Clustering
- **Concept**: Sorts the data within the table (or within each partition) based on the contents of one or more columns.
- **How**: Co-locates rows with similar values in the same storage blocks.
- **Limits**: Can cluster by up to 4 columns. No limit on unique values.
- **Best for**: Columns with high cardinality (e.g., `user_id`, `product_id`) used in filters or aggregations.

### Can you use both?
**Yes!** The best practice for large tables in BigQuery is to **Partition by Date** and then **Cluster by ID** or high-cardinality columns.

### Summary
- **Partitioning**: Splits data into separate folders/files.
- **Clustering**: Sorts data within those folders/files.""",
        "difficulty": "Medium",
        "tags": ["BigQuery", "Optimization"]
    },
    {
        "id": "data-engineering-68",
        "question": "Explain the concept of MapReduce.",
        "answer": """**MapReduce** is a programming model and an associated implementation for processing and generating big data sets with a parallel, distributed algorithm on a cluster.

It was the foundation of the original Hadoop ecosystem.

### The Two Steps

1. **Map**:
   - Takes a set of data and converts it into another set of data, where individual elements are broken down into tuples (key/value pairs).
   - **Example**: Counting words in a document. `("hello", 1), ("world", 1)`.

2. **Reduce**:
   - Takes the output from a map as an input and combines those data tuples into a smaller set of tuples.
   - **Example**: Summing up the counts. `("hello", 2), ("world", 5)`.

### Shuffle and Sort (The hidden step)
Between Map and Reduce, data is transferred across nodes (Shuffled) and sorted so that all values for the same key go to the same reducer.

### Legacy Status
While understanding MapReduce is important for foundational knowledge, modern systems like **Spark** have largely replaced it because they process data in-memory rather than writing intermediate results to disk, making them 100x faster.""",
        "difficulty": "Medium",
        "tags": ["Algorithms", "MapReduce", "Hadoop"]
    },
    {
        "id": "data-engineering-69",
        "question": "What is Hadoop HDFS and how does it work?",
        "answer": """**HDFS (Hadoop Distributed File System)** is the primary storage system used by Hadoop applications. It is designed to store massive datasets reliably and stream those datasets at high bandwidth to user applications.

### Key Concepts

1. **Write Once, Read Many**: Optimized for batch processing rather than interactive use.
2. **Block-Structured**: Files are split into large blocks (typically 128MB or 256MB) and distributed across nodes.
3. **Replication**: Each block is replicated (usually 3 times) across different nodes to ensure fault tolerance. If one node fails, data is not lost.

### Architecture
- **NameNode**: The master node. It manages the filesystem metadata (where files are located) and directs traffic.
- **DataNodes**: The worker nodes. They store the actual data blocks and perform read/write operations directed by the NameNode.

### Modern Context
In cloud environments, HDFS is often replaced by object stores like **Amazon S3** or **Google Cloud Storage**, which separate compute from storage and are cheaper to maintain.""",
        "difficulty": "Medium",
        "tags": ["Hadoop", "HDFS", "Storage"]
    },
    {
        "id": "data-engineering-70",
        "question": "Compare Apache Hive vs Apache Spark SQL.",
        "answer": """Both are used to query large datasets using SQL in a big data environment, but they have different execution engines.

### 1. Apache Hive
- **Execution Engine**: Traditionally uses MapReduce (or Tez/Spark in newer versions).
- **Processing**: Disk-based. It writes intermediate results to disk.
- **Latency**: High latency. Good for heavy, long-running batch jobs where memory is limited.
- **Pros**: Can handle datasets larger than the cluster's memory easily.

### 2. Spark SQL
- **Execution Engine**: Spark (In-memory processing).
- **Processing**: Tries to keep data in memory as much as possible.
- **Latency**: Low latency. Much faster than Hive for interactive queries and iterative processing.
- **Pros**: 10x to 100x faster than traditional Hive. Integrates with Spark's ML and streaming libraries.

### Summary
- **Hive**: Older, disk-based, great for massive batch jobs.
- **Spark SQL**: Modern, memory-based, fast for interactive and batch processing.""",
        "difficulty": "Medium",
        "tags": ["SQL", "Hive", "Spark"]
    }
]

data.extend(new_questions)

with open(filepath, 'w') as f:
    json.dump(data, f, indent=2)

print(f"Successfully appended {len(new_questions)} questions to {filepath}")
