import json
import os

filepath = 'c:/projects/roadmap/scratch/data_engineering_100.json'

with open(filepath, 'r') as f:
    data = json.load(f)

new_questions = [
    {
        "id": "data-engineering-71",
        "question": "What is Presto (Trino) and when should you use it?",
        "answer": """**Presto** (now split into Presto and **Trino**) is an open-source distributed SQL query engine designed for running interactive analytic queries against data sources of all sizes ranging from gigabytes to petabytes.

### Key Characteristics
- **Query Engine Only**: Presto does not store data. It queries data where it lives (HDFS, S3, MySQL, Cassandra, Kafka) without needing to move it.
- **In-Memory**: Processes data in memory, making it very fast.
- **Federated Queries**: You can join data from a table in Hive with a table in PostgreSQL in a single SQL query.

### When to use?
- Interactive ad-hoc analysis by data scientists and analysts.
- Queries that need to span multiple different databases (Federation).
- When you want fast SQL on top of a Data Lake without moving data into a warehouse.

### Presto vs Spark
- **Presto** is optimized for interactive SQL queries (low latency).
- **Spark** is a general-purpose cluster computing framework better suited for complex ETL and machine learning.""",
        "difficulty": "Medium",
        "tags": ["SQL", "Query Engine", "Presto"]
    },
    {
        "id": "data-engineering-72",
        "question": "What is dbt (data build tool) and why is it popular?",
        "answer": """**dbt (data build tool)** is a development framework that combines modular SQL with software engineering best practices to make data transformation reliable and fast.

It is the 'T' in ELT (Extract, Load, Transform).

### Why is it popular?
1. **SQL-based**: Anyone who knows SQL can use dbt to build production-grade pipelines.
2. **Version Control**: dbt code is just SQL files and YAML, making it easy to use with Git.
3. **Testing**: You can write tests in YAML to ensure data quality (e.g., test that a column is unique or not null).
4. **Documentation**: Automatically generates documentation and data lineage graphs from your code.
5. **DRY (Don't Repeat Yourself)**: Uses Jinja templating to allow macros and re-usable code blocks.

### How it works
You write `SELECT` statements. dbt handles turning those statements into tables and views in your data warehouse.""",
        "difficulty": "Easy",
        "tags": ["ETL", "ELT", "dbt"]
    },
    {
        "id": "data-engineering-73",
        "question": "What is a Data Lakehouse?",
        "answer": """A **Data Lakehouse** is a new, open data management architecture that combines the best features of data lakes and data warehouses.

### The Problem it Solves
- **Data Lakes** are great for storing massive amounts of raw data cheaply (S3, GCS), but they lack ACID transactions and good SQL performance.
- **Data Warehouses** are great for fast SQL and ACID transactions, but they are expensive and struggle with unstructured data.

### The Lakehouse Solution
It implements data warehouse-like structures and data management features directly on top of the cheap storage used for data lakes.

### Key Features
- **ACID Transactions**: Ensures data consistency during concurrent reads and writes.
- **Schema Enforcement**: Prevents bad data from corrupting the lake.
- **BI Support**: Fast enough for business intelligence tools to query directly.

### Enabling Technologies
Open-source table formats like **Delta Lake**, **Apache Iceberg**, and **Apache Hudi** make Lakehouses possible.""",
        "difficulty": "Medium",
        "tags": ["Architecture", "Lakehouse"]
    },
    {
        "id": "data-engineering-74",
        "question": "Compare Delta Lake vs Apache Iceberg vs Apache Hudi.",
        "answer": """These are the three major open-source table formats that enable the Data Lakehouse architecture. They all provide ACID transactions, time travel, and schema evolution on top of object storage.

### 1. Delta Lake
- **Backed by**: Databricks.
- **Best for**: Spark-heavy environments. It is tightly integrated with Apache Spark.
- **Pros**: Very fast, mature, great support for Spark.
- **Cons**: Historically less open than others (though now fully open source).

### 2. Apache Iceberg
- **Backed by**: Netflix, Apple, Snowflake.
- **Best for**: Multi-engine environments (Spark, Trino, Flink, Snowflake). It separates the physical data from the table metadata very cleanly.
- **Pros**: Excellent engine agnostic design, great for hidden partitioning.
- **Cons**: Slower adoption in some legacy systems compared to Delta.

### 3. Apache Hudi
- **Backed by**: Uber.
- **Best for**: Streaming and fast upserts/deletes.
- **Pros**: Great for incremental processing and low-latency streaming ingestion.
- **Cons**: Higher complexity to set up and tune.

### Summary
- Use **Delta** if you are all-in on Spark/Databricks.
- Use **Iceberg** if you use many different query engines.
- Use **Hudi** if you need fast, streaming upserts.""",
        "difficulty": "Hard",
        "tags": ["Lakehouse", "Storage Formats"]
    },
    {
        "id": "data-engineering-75",
        "question": "What is ACID compliance in databases?",
        "answer": """ACID is a set of properties that guarantee database transactions are processed reliably.

### A - Atomicity ("All or Nothing")
A transaction is treated as a single unit. Either all of its operations succeed, or none of them do. If one part fails, the whole transaction is rolled back.

### C - Consistency
A transaction must take the database from one valid state to another, maintaining all predefined rules, constraints, and triggers.

### I - Isolation
Concurrent execution of transactions brings the database to a state that would be obtained if transactions were executed sequentially. One transaction cannot see the intermediate state of another.

### D - Durability
Once a transaction has been committed, it will remain committed even in the case of a system failure (e.g., power outage). The data is written to non-volatile memory (disk).

### Importance
Crucial for financial systems and applications where data corruption cannot be tolerated.""",
        "difficulty": "Easy",
        "tags": ["Database", "ACID", "Transactions"]
    },
    {
        "id": "data-engineering-76",
        "question": "Compare ACID vs BASE in databases.",
        "answer": """These are two different philosophies for handling consistency and availability in database systems.

### 1. ACID (Focus on Consistency)
- **Stands for**: Atomicity, Consistency, Isolation, Durability.
- **Consistency**: Immediate Consistency. Data is always correct and up-to-date.
- **Use Case**: Relational DBs (Postgres, MySQL), financial systems.
- **Trade-off**: Harder to scale horizontally.

### 2. BASE (Focus on Availability)
- **Stands for**: Basically Available, Soft state, Eventual consistency.
- **Consistency**: Eventual Consistency. Data will be consistent *at some point* in the future, but might be stale right now.
- **Use Case**: NoSQL DBs (Cassandra, MongoDB), social media feeds, shopping carts.
- **Trade-off**: High scalability and availability at the cost of immediate correctness.

### CAP Theorem Context
- ACID systems choose **Consistency** over Availability when partition failures occur.
- BASE systems choose **Availability** over Consistency.""",
        "difficulty": "Medium",
        "tags": ["Database", "ACID", "BASE"]
    },
    {
        "id": "data-engineering-77",
        "question": "What is the difference between a Message Queue and a Message Broker?",
        "answer": """Both are used for asynchronous communication between services, but they differ in complexity and capabilities.

### 1. Message Queue
- **Concept**: A simple point-to-point communication channel. One message is typically consumed by exactly one consumer.
- **Pattern**: Producer -> Queue -> Consumer.
- **Use Case**: Task distribution, decoupling heavy background jobs.
- **Example**: RabbitMQ (can do both, but fits here), Amazon SQS.

### 2. Message Broker (Pub/Sub)
- **Concept**: A more complex system that allows for Publish/Subscribe patterns. One message can be read by multiple independent consumers.
- **Pattern**: Producer -> Topic -> Multiple Consumers.
- **Use Case**: Event-driven architectures, real-time data streaming.
- **Example**: Apache Kafka, Apache Pulsar.

### Summary
- **Queue**: One-to-one (usually). Good for tasks.
- **Broker**: One-to-many. Good for events and streams.""",
        "difficulty": "Medium",
        "tags": ["Streaming", "Architecture"]
    },
    {
        "id": "data-engineering-78",
        "question": "Explain At-Least-Once, At-Most-Once, and Exactly-Once delivery semantics.",
        "answer": """In distributed streaming systems (like Kafka), these define the guarantees for message delivery.

### 1. At-Most-Once
- **Guarantee**: Messages may be lost but are never delivered more than once.
- **How**: Producer sends message and doesn't wait for ack. Or consumer reads message and commits offset *before* processing.
- **Use Case**: Real-time sensor data where losing a data point is okay, but duplicates are bad.

### 2. At-Least-Once
- **Guarantee**: Messages are never lost but may be delivered more than once (duplicates).
- **How**: Producer retries until it gets an ack. Consumer commits offset only *after* processing.
- **Use Case**: Most common. Good when you cannot afford to lose data and can handle duplicates downstream.

### 3. Exactly-Once
- **Guarantee**: Messages are delivered exactly once. No loss, no duplicates.
- **How**: Requires heavy coordination between producer, broker, and consumer (transactions).
- **Use Case**: Financial transactions where duplicates cause major errors.""",
        "difficulty": "Hard",
        "tags": ["Streaming", "Kafka", "Semantics"]
    },
    {
        "id": "data-engineering-79",
        "question": "What is Consumer Lag in Kafka and how do you monitor it?",
        "answer": """**Consumer Lag** is the delay between the time a message is written to a Kafka topic and the time it is read by a consumer.

### Calculation
`Lag = Latest produced offset - Current consumer committed offset`

### Why it matters
- High lag means your real-time pipeline is no longer real-time; it is falling behind.
- Can be caused by a slow consumer, a sudden burst of data, or network issues.

### How to fix it?
1. **Scale out**: Add more consumers to the consumer group (up to the number of partitions).
2. **Optimize**: Improve consumer processing logic (e.g., use batching or multi-threading).
3. **Hardware**: Give consumers more CPU/Memory.

### Monitoring Tools
- Kafka Burrow, Prometheus with Grafana, or Datadog.""",
        "difficulty": "Medium",
        "tags": ["Kafka", "Monitoring", "Lag"]
    },
    {
        "id": "data-engineering-80",
        "question": "How does Kafka scale horizontally?",
        "answer": """Kafka scales horizontally primarily through **Topics** and **Partitions**.

### 1. Partitions
A topic is divided into one or more partitions. Each partition is an ordered, immutable sequence of messages.
- **Distribution**: Partitions are distributed across different brokers in the cluster.
- **Parallelism**: Multiple consumers in a consumer group can read from different partitions simultaneously.

### 2. Scaling Producers and Consumers
- **Producers**: Can write to different partitions in parallel.
- **Consumers**: You can add more consumers to a consumer group to share the load. **Rule**: You cannot have more active consumers in a group than the number of partitions in the topic (extra consumers will sit idle).

### 3. Broker Scaling
You can add more brokers to the cluster. Kafka will reassign some partitions to the new brokers to balance the load.

### Summary
To handle more data throughput in Kafka, you increase the number of **partitions** for a topic and add more **brokers** and **consumers**."""
    }
]

data.extend(new_questions)

with open(filepath, 'w') as f:
    json.dump(data, f, indent=2)

print(f"Successfully appended {len(new_questions)} questions to {filepath}")
