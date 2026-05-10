import json
import os

filepath = 'c:/projects/roadmap/scratch/data_engineering_100.json'

with open(filepath, 'r') as f:
    data = json.load(f)

new_questions = [
    {
        "id": "data-engineering-11",
        "question": "Explain CAP Theorem and its relevance to Data Engineering.",
        "answer": """**CAP Theorem** states that a distributed system can deliver at most two of the following three guarantees:
- **Consistency**: Every read receives the most recent write or an error.
- **Availability**: Every request receives a (non-error) response, without the guarantee that it contains the most recent write.
- **Partition Tolerance**: The system continues to operate despite an arbitrary number of messages being dropped (or delayed) by the network between nodes.

### The Trade-off
Since network partitions are inevitable in distributed systems, a system must choose between Consistency and Availability when a partition occurs.

1. **CP (Consistency + Partition Tolerance)**:
   - If a partition occurs, the system stops accepting writes to ensure data consistency.
   - **Example**: HBase, MongoDB (default), BigTable.
2. **AP (Availability + Partition Tolerance)**:
   - If a partition occurs, nodes accept writes and reads, but data might be inconsistent temporarily.
   - **Example**: Cassandra, DynamoDB, CouchDB.

### Relevance in Data Engineering
- When building real-time pipelines, you must choose between consistency (accurate data) and availability (no downtime).
- Data warehouses are typically CP or CA (if not distributed across network partitions), while Data Lakes/NoSQL stores often lean towards AP for scale.""",
        "difficulty": "Hard",
        "tags": ["Architecture", "CAP Theorem", "Distributed Systems"]
    },
    {
        "id": "data-engineering-12",
        "question": "Difference between ACID and BASE in databases?",
        "answer": """These are two different consistency models for databases.

### 1. ACID (Traditional RDBMS)
Ensures strict consistency and reliability.
- **Atomicity**: All or nothing.
- **Consistency**: Valid state to valid state.
- **Isolation**: Concurrent transactions don't interfere.
- **Durability**: Committed data is permanent.
- **Best for**: OLTP systems, financial transactions.

### 2. BASE (NoSQL / Big Data)
Prioritizes availability and scalability over strict consistency.
- **Basically Available**: The system guarantees availability.
- **Soft state**: The state of the system may change over time, even without input (due to eventual consistency).
- **Eventual consistency**: The system will become consistent eventually.
- **Best for**: Social media, analytics, big data systems where temporary inconsistency is acceptable.

### Summary
- **ACID**: Strict consistency. Slower scaling.
- **BASE**: Eventual consistency. Highly scalable.""",
        "difficulty": "Medium",
        "tags": ["Database", "ACID", "BASE"]
    },
    {
        "id": "data-engineering-13",
        "question": "Explain the architecture of Apache Kafka.",
        "answer": """Apache Kafka is a distributed event streaming platform used for high-performance data pipelines and streaming analytics.

### Core Components

1. **Producer**: Sends data to Kafka topics.
2. **Broker**: Kafka servers that store the data. A cluster consists of multiple brokers.
3. **Topic**: A category or feed name to which records are stored.
4. **Partition**: Topics are divided into partitions for scalability and parallelism.
5. **Consumer**: Reads data from Kafka topics.

### Architecture Diagram

```mermaid
graph LR
    P1[Producer 1] --> T1[Topic A / Part 1]
    P2[Producer 2] --> T2[Topic A / Part 2]
    
    subgraph Kafka Cluster
        T1 --> B1[Broker 1]
        T2 --> B2[Broker 2]
    end
    
    B1 --> C1[Consumer 1]
    B2 --> C2[Consumer 2]
    
    style B1 fill:#6366f1,color:#fff
    style B2 fill:#6366f1,color:#fff
```

### Key Features
- **Append-only log**: Data is written sequentially to disk, making it extremely fast.
- **Retention**: Data is stored for a configurable period, not deleted immediately after read.""",
        "difficulty": "Medium",
        "tags": ["Kafka", "Streaming", "Architecture"]
    },
    {
        "id": "data-engineering-14",
        "question": "How do Kafka Partitions and Consumer Groups work together?",
        "answer": """Kafka uses partitions to scale topics and consumer groups to scale consumers.

### Partitions
- A topic is split into ordered, immutable sequences of records called partitions.
- Partitions allow a topic to be distributed across multiple brokers.
- Partitions are the unit of parallelism in Kafka.

### Consumer Groups
- A consumer group is a set of consumers that cooperate to consume data from a topic.
- **Rule**: Each partition in a topic is assigned to exactly **one** consumer in a consumer group.
- If you have more consumers than partitions, the extra consumers will be idle.
- If you have fewer consumers than partitions, some consumers will read from multiple partitions.

### Visual Example

```mermaid
graph TD
    subgraph Topic A
        P1[Partition 1]
        P2[Partition 2]
        P3[Partition 3]
    end
    
    subgraph Consumer Group X
        C1[Consumer 1]
        C2[Consumer 2]
    end
    
    P1 --> C1
    P2 --> C1
    P3 --> C2
```

### Why use Consumer Groups?
They allow you to scale consumption by adding more consumers, ensuring that messages are processed in parallel without duplication.""",
        "difficulty": "Hard",
        "tags": ["Kafka", "Streaming"]
    },
    {
        "id": "data-engineering-15",
        "question": "What is Exactly-Once processing in Kafka and how is it achieved?",
        "answer": """In stream processing, message delivery semantics are crucial:
1. **At-least-once**: Messages may be processed more than once (no data loss, but duplicates).
2. **At-most-once**: Messages are processed at most once (no duplicates, but data loss possible).
3. **Exactly-once**: Messages are processed exactly once (no loss, no duplicates).

### How Kafka achieves Exactly-Once (EO)

Kafka introduced transactions and idempotent producers to support EO semantics.

1. **Idempotent Producers**:
   - Ensures that messages sent to a broker are not duplicated even if the producer retries due to network errors.
   - Achieved by assigning a unique sequence number to each message.

2. **Transactional Messaging**:
   - Allows a producer to send a batch of messages to multiple partitions atomically.
   - Consumers are configured with `isolation.level=read_committed` to only read messages that are part of a committed transaction.

### Use Case
Critical for financial systems or any pipeline where duplicate data leads to incorrect aggregations.""",
        "difficulty": "Hard",
        "tags": ["Kafka", "Streaming", "Advanced"]
    },
    {
        "id": "data-engineering-16",
        "question": "Explain the core concepts of Apache Airflow.",
        "answer": """Apache Airflow is a platform to programmatically author, schedule, and monitor workflows.

### Core Concepts

1. **DAG (Directed Acyclic Graph)**:
   - A collection of all the tasks you want to run, organized in a way that reflects their relationships and dependencies.
   - It is "Directed" (has a flow) and "Acyclic" (cannot loop).

2. **Operator**:
   - Determines what actually gets done. It is a template for a single task.
   - Examples: `BashOperator`, `PythonOperator`, `MySqlOperator`.

3. **Task**:
   - An instance of an operator. It represents a node in the DAG.

4. **Task Instance**:
   - A specific run of a task for a given execution date.

### Workflow Example

```python
from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime

with DAG('my_dag', start_date=datetime(2023, 1, 1)) as dag:
    task1 = BashOperator(task_id='t1', bash_command='echo 1')
    task2 = BashOperator(task_id='t2', bash_command='echo 2')
    task1 >> task2  # Dependency
```

### Why use Airflow?
- Python-based (code as configuration).
- Rich UI for monitoring.
- Highly extensible with custom operators.""",
        "difficulty": "Easy",
        "tags": ["Airflow", "Orchestration"]
    },
    {
        "id": "data-engineering-17",
        "question": "What are Airflow Executors? Name the common types.",
        "answer": """Executors in Airflow are the mechanism by which task instances get run. They determine *where* and *how* tasks are executed.

### Common Executors

1. **SequentialExecutor**:
   - Runs one task at a time.
   - Uses SQLite (which doesn't support concurrent connections).
   - **Use case**: Local development and testing only.

2. **LocalExecutor**:
   - Runs tasks in parallel on the same machine as the scheduler.
   - Uses a database like PostgreSQL or MySQL that supports multiple connections.
   - **Use case**: Small to medium workloads where a single machine is sufficient.

3. **CeleryExecutor**:
   - Distributes task execution across a cluster of worker nodes using Celery.
   - Highly scalable.
   - **Use case**: Production environments with heavy workloads.

4. **KubernetesExecutor**:
   - Spawns a new pod in a Kubernetes cluster for each task instance.
   - Provides excellent isolation and dynamic scaling.
   - **Use case**: Cloud-native environments.""",
        "difficulty": "Medium",
        "tags": ["Airflow", "Orchestration"]
    },
    {
        "id": "data-engineering-18",
        "question": "Compare Inmon vs Kimball methodologies in Data Warehousing.",
        "answer": """These are the two classic approaches to designing a data warehouse.

### 1. Inmon (Top-Down)
- **Concept**: Create an enterprise data model first.
- **Structure**: Normalized (3NF) centralized data warehouse.
- **Data flow**: Source -> Staging -> Central DW -> Data Marts (for specific departments).
- **Pros**: Low redundancy, high data integrity, easy to update.
- **Cons**: High initial cost, takes longer to deliver value.

### 2. Kimball (Bottom-Up)
- **Concept**: Focus on business processes first.
- **Structure**: De-normalized dimensional model (Star Schema).
- **Data flow**: Source -> Staging -> Dimensional Data Warehouse (made of conformed data marts).
- **Pros**: Fast to implement, delivers value quickly, easier for business users to query.
- **Cons**: Higher redundancy, harder to maintain as the enterprise grows.

### Summary
- **Inmon**: Focuses on "The Single Version of Truth".
- **Kimball**: Focuses on "Ease of Use and Speed".
- **Modern Approach**: Often a hybrid, using Kimball-style modeling on top of an Inmon-style or Data Lake storage layer.""",
        "difficulty": "Medium",
        "tags": ["Data Modeling", "Warehousing"]
    },
    {
        "id": "data-engineering-19",
        "question": "What are the common types of NoSQL databases and their use cases?",
        "answer": """NoSQL databases are non-relational and designed for scale and flexibility.

### 1. Key-Value Stores
- **Concept**: Stores data as a collection of key-value pairs.
- **Use Case**: Caching, session management.
- **Examples**: Redis, DynamoDB.

### 2. Document Stores
- **Concept**: Stores data in JSON/BSON documents.
- **Use Case**: Content management, e-commerce catalogs.
- **Examples**: MongoDB, CouchDB.

### 3. Column-Family (Wide-Column) Stores
- **Concept**: Stores data in columns instead of rows, optimized for high write throughput.
- **Use Case**: Time-series data, IoT, logging.
- **Examples**: Cassandra, HBase.

### 4. Graph Databases
- **Concept**: Stores data as nodes and edges (relationships).
- **Use Case**: Social networks, fraud detection, recommendation engines.
- **Examples**: Neo4j, Amazon Neptune.

### When to choose NoSQL?
- When you have unstructured or semi-structured data.
- When you need to scale horizontally to handle massive data volumes.
- When you don't need complex ACID transactions across multiple tables.""",
        "difficulty": "Easy",
        "tags": ["Database", "NoSQL"]
    },
    {
        "id": "data-engineering-20",
        "question": "What is a Data Lakehouse and how is it enabled by Delta Lake or Iceberg?",
        "answer": """A **Data Lakehouse** is a new data management paradigm that combines the best features of data lakes and data warehouses.

### The Problem it Solves
- **Data Lakes** are cheap and scale well but lack ACID transactions and good SQL performance.
- **Data Warehouses** have great SQL performance and ACID transactions but are expensive and don't scale well for unstructured data.

### How it works
The Lakehouse architecture adds a metadata and transactional layer on top of open file formats (like Parquet) stored in a Data Lake (like S3).

### Enabling Technologies: Delta Lake / Apache Iceberg
These technologies provide the storage layer for the Lakehouse:

1. **ACID Transactions**: Ensures data integrity during concurrent reads and writes.
2. **Time Travel (Data Versioning)**: Allows querying previous versions of the data.
3. **Schema Evolution**: Allows safely changing the table schema over time.
4. **Unified Batch and Streaming**: Can handle both types of data in the same table.

### Summary
A Lakehouse allows you to run BI queries and Machine Learning workloads on the same cheap storage (Data Lake) without moving data to a separate warehouse.""",
        "difficulty": "Medium",
        "tags": ["Architecture", "Lakehouse", "Delta Lake"]
    }
]

data.extend(new_questions)

with open(filepath, 'w') as f:
    json.dump(data, f, indent=2)

print(f"Successfully appended {len(new_questions)} questions to {filepath}")
