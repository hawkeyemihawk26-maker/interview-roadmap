import json
import os

filepath = 'c:/projects/roadmap/scratch/data_engineering_100.json'

questions = [
    {
        "id": "data-engineering-1",
        "question": "What is the difference between ETL and ELT?",
        "answer": """**ETL (Extract, Transform, Load)** and **ELT (Extract, Load, Transform)** are two different approaches to moving and processing data from source systems to a target system (like a data warehouse).

### 1. ETL (Traditional)
In ETL, data is transformed *before* it is loaded into the target system. This typically happens in a separate staging area or ETL server.
- **Extract**: Pull data from sources.
- **Transform**: Clean, aggregate, and structure data.
- **Load**: Write data to the warehouse.
- **Best for**: Small to medium datasets, when target systems are slow at processing, or when strict privacy rules require data masking before storage.

### 2. ELT (Modern)
In ELT, data is loaded into the target system *first*, and transformations are performed using the processing power of the target system (e.g., Snowflake, BigQuery).
- **Extract**: Pull data from sources.
- **Load**: Write raw data directly to the warehouse/lake.
- **Transform**: Use SQL or processing engines within the target system to transform data.
- **Best for**: Big data, cloud data warehouses, and when you want to preserve raw data for future use.

### Architecture Comparison

```mermaid
graph TD
    subgraph ETL
        S1[Source] --> E[Extract]
        E --> T[Transform]
        T --> L[Load]
        L --> DW1[(Data Warehouse)]
    end
    
    subgraph ELT
        S2[Source] --> E2[Extract]
        E2 --> L2[Load]
        L2 --> DL[(Data Lake / DW)]
        DL --> T2[Transform]
        T2 --> DW2[(Modeled DW)]
    end
    
    style T fill:#f59e0b,color:#fff
    style L2 fill:#10b981,color:#fff
```

### Summary
- **ETL**: Transform outside the warehouse. Good for legacy systems.
- **ELT**: Transform inside the warehouse. Leverages cloud scalability.""",
        "difficulty": "Easy",
        "tags": ["ETL", "ELT", "Architecture"]
    },
    {
        "id": "data-engineering-2",
        "question": "Difference between Star Schema and Snowflake Schema?",
        "answer": """Both are dimensional modeling techniques used in data warehouses, but they differ in how dimension tables are structured.

### 1. Star Schema
A central fact table is surrounded by de-normalized dimension tables. It looks like a star.
- **Dimensions**: Are not normalized (contain redundant data).
- **Joins**: Fewer joins required (faster queries).
- **Storage**: Uses more storage due to redundancy.
- **Maintenance**: Harder to maintain due to redundancy.

### 2. Snowflake Schema
An extension of the Star Schema where dimension tables are normalized, splitting data into additional tables.
- **Dimensions**: Are normalized (less redundancy).
- **Joins**: More joins required (can be slower).
- **Storage**: Uses less storage.
- **Maintenance**: Easier to maintain.

### Visual Comparison

```mermaid
graph TD
    subgraph Star Schema
        F[Fact Table] --> D1[Dim Customer]
        F --> D2[Dim Product]
        F --> D3[Dim Time]
    end
    
    subgraph Snowflake Schema
        F2[Fact Table] --> D21[Dim Customer]
        F2 --> D22[Dim Product]
        D22 --> D221[Dim Category]
        F2 --> D23[Dim Time]
    end
```

### When to use which?
- **Use Star Schema** for simpler queries, better performance, and when storage cost is not a primary concern.
- **Use Snowflake Schema** when dimension tables are very large and normalizing them saves significant space, or for specialized OLAP tools.""",
        "difficulty": "Easy",
        "tags": ["Data Modeling", "Warehousing"]
    },
    {
        "id": "data-engineering-3",
        "question": "What are Slowly Changing Dimensions (SCD)? Explain Types 1, 2, and 3.",
        "answer": """**Slowly Changing Dimensions (SCD)** are dimensions that change slowly over time rather than changing on a regular schedule. For example, a customer's address or a product's category.

### SCD Type 1: Overwrite
The new data overwrites the old data. No history is kept.
- **Pros**: Simple to implement, saves space.
- **Cons**: History is lost.
- **Example**: If a customer moves from NY to CA, the record is updated to CA. Past sales appear as if they happened in CA.

### SCD Type 2: Add New Row (Most Common)
A new record is added for the new value, and the old record is marked as inactive or given an end date.
- **Pros**: Full history is preserved.
- **Cons**: Table size grows; requires complex queries to handle effective dates.
- **Fields added**: `start_date`, `end_date`, `current_flag`.

### SCD Type 3: Add New Column
The current value and the previous value are stored in the same row.
- **Pros**: Good for tracking limited history without adding rows.
- **Cons**: Only tracks a limited amount of history (e.g., current and previous).
- **Fields added**: `previous_address`.

### Summary Table
| Type | History | Implementation | Data Volume |
| :--- | :--- | :--- | :--- |
| **Type 1** | None | Overwrite | Small |
| **Type 2** | Full | Insert New Row | Large |
| **Type 3** | Partial | Add New Column | Small |""",
        "difficulty": "Medium",
        "tags": ["Data Modeling", "SCD"]
    },
    {
        "id": "data-engineering-4",
        "question": "Explain the architecture of Apache Spark.",
        "answer": """Apache Spark is a distributed computing system designed for fast computation. It uses a master-slave architecture.

### Core Components

1. **Driver Program**:
   - The process that runs the `main()` function of the application.
   - It creates the `SparkContext` or `SparkSession`.
   - It converts the user program into tasks and schedules them on executors.

2. **Cluster Manager**:
   - Manages resources across the cluster.
   - Examples: Standalone, Apache Mesos, Hadoop YARN, Kubernetes.

3. **Executors**:
   - Worker nodes that execute the tasks assigned by the driver.
   - They store data in memory or disk (RDD caching).
   - They return results to the driver.

### Architecture Diagram

```mermaid
graph TD
    subgraph Driver
        SC[SparkSession / SparkContext]
    end
    
    CM[Cluster Manager]
    
    subgraph Worker Node 1
        E1[Executor] --> T1[Task]
        E1 --> T2[Task]
    end
    
    subgraph Worker Node 2
        E2[Executor] --> T3[Task]
        E2 --> T4[Task]
    end
    
    Driver -->|Requests Resources| CM
    CM -->|Allocates Resources| Worker Node 1
    CM -->|Allocates Resources| Worker Node 2
    Driver -->|Sends Tasks| E1
    Driver -->|Sends Tasks| E2
```

### Key Concept: DAG (Directed Acyclic Graph)
Spark creates a DAG of stages to execute. This allows Spark to optimize the execution plan (e.g., pipelining transformations) before running any tasks.""",
        "difficulty": "Medium",
        "tags": ["Spark", "Architecture", "Distributed Systems"]
    },
    {
        "id": "data-engineering-5",
        "question": "Difference between RDD, DataFrame, and Dataset in Spark?",
        "answer": """Spark provides three main data abstractions.

### 1. RDD (Resilient Distributed Dataset)
- The basic abstraction in Spark.
- **Type-safe**: Yes (Compile-time type safety).
- **Optimization**: No built-in optimization (no Catalyst optimizer).
- **Use case**: Low-level data manipulation, unstructured data.

### 2. DataFrame
- Distributed collection of data organized into named columns (like a table in a relational DB).
- **Type-safe**: No (Runtime type safety).
- **Optimization**: Uses Catalyst Optimizer and Tungsten execution engine.
- **Use case**: Structured data, SQL queries, high-level data processing.

### 3. Dataset
- An extension of DataFrames that provides type safety. Available only in Scala and Java (not Python, because Python is dynamically typed).
- **Type-safe**: Yes (Compile-time type safety).
- **Optimization**: Uses Catalyst Optimizer.
- **Use case**: When you want both type safety and optimization.

### Summary
- **RDD**: Low level, no optimization, type-safe.
- **DataFrame**: High level, optimized, not type-safe (untyped).
- **Dataset**: High level, optimized, type-safe.""",
        "difficulty": "Medium",
        "tags": ["Spark", "RDD", "DataFrame"]
    },
    {
        "id": "data-engineering-6",
        "question": "Explain different types of joins in Spark and when to use them.",
        "answer": """Joining datasets is a common but expensive operation in Spark because it often requires moving data across the cluster (shuffling).

### 1. Shuffle Hash Join
- Spark hashes the join key and redistributes data across the cluster so that rows with the same key end up on the same node.
- **When to use**: When both tables are large and cannot fit in memory.
- **Cost**: High network I/O due to shuffling.

### 2. Broadcast Hash Join (Map-Side Join)
- One table is small enough to fit in the memory of a single executor. Spark broadcasts the small table to all worker nodes.
- **When to use**: When one table is small (e.g., a dimension table) and the other is large.
- **Cost**: Low. No shuffling of the large table. Very fast.

### 3. Sort Merge Join
- Spark shuffles the data so that rows with the same key are on the same node, then sorts the data on both sides, and finally merges them.
- **When to use**: Default join for large tables in Spark 2.3+. Very robust.

### How to optimize joins in Spark?
1. Use **Broadcast joins** whenever possible (adjust `spark.sql.autoBroadcastJoinThreshold`).
2. **Bucket** the data on the join key to avoid shuffles.
3. Filter data *before* the join to reduce data volume.""",
        "difficulty": "Hard",
        "tags": ["Spark", "Optimization", "Joins"]
    },
    {
        "id": "data-engineering-7",
        "question": "Data Lake vs Data Warehouse vs Data Lakehouse?",
        "answer": """The evolution of data storage architectures.

### 1. Data Warehouse
- **Data**: Structured (schema-on-write).
- **Storage**: Expensive, coupled with compute.
- **Use Case**: BI, reporting, historical analysis.
- **Pros**: Fast SQL queries, ACID transactions.
- **Cons**: Cannot store unstructured data, hard to scale.

### 2. Data Lake
- **Data**: Any type (Structured, Semi-structured, Unstructured). Schema-on-read.
- **Storage**: Cheap (S3, ADLS), decoupled from compute.
- **Use Case**: Machine Learning, Data Science, Big Data processing.
- **Pros**: Highly scalable, low cost, stores raw data.
- **Cons**: No ACID transactions, "Data Swamp" risk, slow SQL queries.

### 3. Data Lakehouse (Modern)
- Combines the best of both worlds: The low cost and scale of a Data Lake with the ACID transactions and governance of a Data Warehouse.
- **Enabled by**: Formats like Delta Lake, Apache Iceberg, Apache Hudi.
- **Use Case**: All workloads (BI + AI).

### Architecture Evolution

```mermaid
graph TD
    subgraph Warehouse
        S1[Raw Data] --> T1[ETL] --> DW[(Data Warehouse)] --> BI1[BI / SQL]
    end
    
    subgraph Lakehouse
        S2[Raw Data] --> DL[(Data Lake)]
        subgraph Lakehouse Layer
            DL --> M[Metadata / ACID]
        end
        M --> BI2[BI / SQL]
        M --> DS[Data Science / ML]
    end
```""",
        "difficulty": "Medium",
        "tags": ["Architecture", "Data Lake", "Lakehouse"]
    },
    {
        "id": "data-engineering-8",
        "question": "How does MapReduce work?",
        "answer": """MapReduce is a programming model for processing large data sets with a parallel, distributed algorithm on a cluster.

### The Two Main Phases

1. **Map Phase**:
   - Takes a set of data and converts it into another set of data, where individual elements are broken down into tuples (key/value pairs).
   - Example: Input "apple banana apple" -> Output `(apple, 1)`, `(banana, 1)`, `(apple, 1)`.

2. **Reduce Phase**:
   - Takes the output from a map as an input and combines those data tuples into a smaller set of tuples.
   - Example: Input `(apple, 1)`, `(apple, 1)`, `(banana, 1)` -> Output `(apple, 2)`, `(banana, 1)`.

### The Complete Workflow

```mermaid
graph TD
    I[Input Data] --> S[Split]
    S --> M1[Map]
    S --> M2[Map]
    M1 --> SH[Shuffle & Sort]
    M2 --> SH
    SH --> R1[Reduce]
    SH --> R2[Reduce]
    R1 --> O[Output Data]
    R2 --> O
```

### Why did Spark replace MapReduce?
MapReduce writes intermediate results to disk after every map and reduce operation. Spark keeps data in memory, making it up to 100x faster for iterative algorithms.""",
        "difficulty": "Medium",
        "tags": ["Hadoop", "MapReduce", "Big Data"]
    },
    {
        "id": "data-engineering-9",
        "question": "Difference between Columnar and Row-oriented databases?",
        "answer": """How data is stored on disk significantly affects query performance.

### 1. Row-Oriented (OLTP)
Data is stored row by row.
- **Example**: PostgreSQL, MySQL, Oracle.
- **Best for**: Transactional systems where you need to read or write entire records (e.g., "Get user details").
- **Pros**: Fast inserts and updates.
- **Cons**: Slow for aggregations on a single column across many rows.

### 2. Column-Oriented (OLAP)
Data is stored column by column.
- **Example**: Snowflake, Redshift, ClickHouse, Parquet files.
- **Best for**: Analytical systems where you query a few columns across millions of rows (e.g., "Calculate average sales").
- **Pros**: Extremely fast aggregations, high compression ratios (similar data types are stored together).
- **Cons**: Slow for single-row lookups or inserts.

### Visual Storage

```text
Row Storage:
[ID1, Name1, Age1], [ID2, Name2, Age2], [ID3, Name3, Age3]

Column Storage:
[ID1, ID2, ID3], [Name1, Name2, Name3], [Age1, Age2, Age3]
```""",
        "difficulty": "Easy",
        "tags": ["Database", "OLAP", "OLTP"]
    },
    {
        "id": "data-engineering-10",
        "question": "What is the Parquet file format and why is it used?",
        "answer": """**Apache Parquet** is an open-source, column-oriented data file format designed for efficient data storage and retrieval.

### Key Features

1. **Columnar Storage**: Stores data by column rather than by row. This is ideal for OLAP workloads.
2. **Compression**: Highly efficient compression because data in a column is of the same type.
3. **Predicate Pushdown (Filter Pushdown)**: Allows reading only the parts of the file that match the query filter, skipping irrelevant data.
4. **Projection Pushdown**: Allows reading only the requested columns, ignoring the rest.
5. **Metadata**: Stores metadata (min, max, null count) at the file and row-group level, enabling Spark to skip reading entire blocks of data.

### Use Case
Parquet is the de facto standard for storing data in Data Lakes when using processing engines like Spark, Presto, or AWS Athena.""",
        "difficulty": "Medium",
        "tags": ["File Formats", "Parquet", "Big Data"]
    }
]

with open(filepath, 'w') as f:
    json.dump(questions, f, indent=2)

print(f"Successfully generated {len(questions)} questions in {filepath}")
