import json
import os

filepath = 'c:/projects/roadmap/scratch/data_engineering_100.json'

with open(filepath, 'r') as f:
    data = json.load(f)

new_questions = [
    {
        "id": "data-engineering-41",
        "question": "What is CDC (Change Data Capture) and how is it used?",
        "answer": """**CDC (Change Data Capture)** is a set of software design patterns used to determine, track, and capture the data that has changed in a database so that action can be taken using the changed data.

### How it works
Instead of querying the entire database periodically (which is slow and resource-intensive), CDC listens to the database's transaction log (e.g., Write-Ahead Log in Postgres, Binlog in MySQL). Whenever an insert, update, or delete happens, CDC captures it in real-time.

### Use Cases
1. **Database Replication**: Keeping a read replica or a data warehouse in sync with the production transactional database with low latency.
2. **Microservices integration**: Propagating changes from one service's DB to another service.
3. **Cache invalidation**: Updating Redis or Memcached when data in the main DB changes.

### Popular Tools
- **Debezium** (open-source, integrates with Kafka).
- AWS Database Migration Service (DMS).""",
        "difficulty": "Medium",
        "tags": ["Architecture", "CDC", "Streaming"]
    },
    {
        "id": "data-engineering-42",
        "question": "What is a Schema Registry in Kafka and why is it needed?",
        "answer": """Kafka stores and transports data as raw bytes. It does not know the structure (schema) of the data being sent.

### The Problem
If a producer changes the schema of a message (e.g., renames a field) without notifying the consumer, the consumer will fail to parse the message and crash. This is called a "poison pill".

### The Solution: Schema Registry
A **Schema Registry** is a separate service that stores a repository of schemas for your Kafka topics.
- **Producers**: Before sending data, the producer checks with the registry to ensure the schema is valid and registered. It sends the message with a schema ID.
- **Consumers**: Use the schema ID to fetch the schema from the registry and deserialize the message correctly.

### Benefits
- **Schema Evolution**: Supports backward, forward, or full compatibility checks to ensure updates don't break existing consumers.
- **Payload size**: Messages are smaller because they don't need to carry the full schema, only the schema ID.""",
        "difficulty": "Hard",
        "tags": ["Kafka", "Streaming", "Governance"]
    },
    {
        "id": "data-engineering-43",
        "question": "Explain Spark Adaptive Query Execution (AQE).",
        "answer": """**Adaptive Query Execution (AQE)** is an optimization feature introduced in Spark 3.0 that re-optimizes the query execution plan at runtime based on the statistics of the data being processed.

Traditionally, Spark creates an execution plan before running the query (static optimization). AQE makes adjustments *during* execution.

### Three Main Features of AQE

1. **Dynamically Coalescing Shuffle Partitions**:
   - If Spark notices that post-shuffle data is small, it combines small partitions into larger ones to avoid the overhead of running too many small tasks.

2. **Dynamically Switching Join Strategies**:
   - If after filtering data, one side of a join becomes small enough to fit in memory, AQE converts a Sort-Merge Join into a much faster Broadcast Hash Join.

3. **Dynamically Handling Data Skew**:
   - If AQE detects that some partitions are significantly larger than others, it splits those large partitions into smaller ones to balance the workload across tasks.

### How to enable it?
Set `spark.sql.adaptive.enabled = true` (It is enabled by default in Spark 3.2+).""",
        "difficulty": "Hard",
        "tags": ["Spark", "Optimization", "Advanced"]
    },
    {
        "id": "data-engineering-44",
        "question": "Compare DAG in Apache Airflow vs DAG in Apache Spark.",
        "answer": """Both systems use the concept of a Directed Acyclic Graph (DAG), but they use it at different levels of abstraction.

### 1. Airflow DAG (Macro Level)
- **Concept**: A DAG of **workflows and tasks**.
- **Nodes**: High-level operators (e.g., Python scripts, SQL queries, Spark jobs).
- **Control**: Scheduled by time or external triggers.
- **Granularity**: Coarse-grained. One task might process millions of rows or run a whole Spark job.

### 2. Spark DAG (Micro Level)
- **Concept**: A DAG of **data transformations** within a single application.
- **Nodes**: RDD transformations (e.g., `map`, `filter`, `reduceByKey`).
- **Control**: Triggered when an "action" (like `collect()` or `save()`) is called.
- **Granularity**: Fine-grained. Operates on individual data partitions and rows.

### Summary
You often use an **Airflow DAG** to trigger a **Spark job**, which in turn creates its own **Spark DAG** to process the data.""",
        "difficulty": "Medium",
        "tags": ["Airflow", "Spark", "DAG"]
    },
    {
        "id": "data-engineering-45",
        "question": "Data Governance vs Data Management?",
        "answer": """These two terms are related but refer to different aspects of handling data in an organization.

### 1. Data Governance (The Rules)
- **Concept**: The strategy, policies, and standards that define who has access to what data, and how that data can be used. It answers the "What" and the "Who".
- **Focus**: Security, compliance (GDPR), data quality, and data ownership.
- **Analogy**: The laws and regulations of a country.

### 2. Data Management (The Execution)
- **Concept**: The actual implementation and operations to collect, store, and process data according to governance rules. It answers the "How".
- **Focus**: Database administration, ETL pipeline building, storage optimization.
- **Analogy**: The infrastructure and police enforcing the laws.

### Summary
Governance creates the rules; Management follows them.""",
        "difficulty": "Easy",
        "tags": ["Governance", "Management"]
    },
    {
        "id": "data-engineering-46",
        "question": "What is a Data Catalog and why is it used?",
        "answer": """A **Data Catalog** is a organized inventory of data assets in the organization. It uses metadata to help data professionals collect, organize, access, and enrich metadata to support data discovery and governance.

### Key Features
1. **Search and Discovery**: Allows users to search for datasets using keywords (e.g., "customer sales").
2. **Metadata Storage**: Stores information about tables (schemas, columns, types, owners).
3. **Data Lineage**: Shows how data moves from source to target (as discussed in Q24).
4. **Data Profiling**: Shows statistics about the data (e.g., min, max, null counts).

### Popular Tools
- Amundsen (Open-source by Lyft).
- DataHub (Open-source by LinkedIn).
- Apache Atlas.
- Commercial: Collibra, Alation.""",
        "difficulty": "Easy",
        "tags": ["Governance", "Data Catalog"]
    },
    {
        "id": "data-engineering-47",
        "question": "Explain the concept of Data Mesh.",
        "answer": """**Data Mesh** is a modern sociotechnical paradigm for data architecture, proposed by Zhamak Dehghani. It shifts from a centralized data architecture (monolithic data lake/warehouse) to a decentralized, domain-driven architecture.

### The 4 Core Principles of Data Mesh

1. **Domain-oriented decentralized data ownership and architecture**:
   - Instead of one central data team, domain teams (like Sales, Marketing) own and manage their own data pipelines.

2. **Data as a product**:
   - Domain teams are responsible for treating their data as a product and serving it to other teams with high quality and documentation.

3. **Self-serve data infrastructure as a platform**:
   - A central team provides the tools and infrastructure (like Spark, Snowflake, Kafka) so domain teams can easily build their data products.

4. **Federated computational governance**:
   - Global rules and standards are enforced automatically across all domains to ensure interoperability.

### Why use it?
To solve the bottleneck of a single, overloaded central data team in large organizations.""",
        "difficulty": "Hard",
        "tags": ["Architecture", "Data Mesh"]
    },
    {
        "id": "data-engineering-48",
        "question": "What is Idempotency in Data Pipelines and why is it important?",
        "answer": """**Idempotency** is the property of certain operations in mathematics and computer science whereby they can be applied multiple times without changing the result beyond the initial application.

In Data Engineering, a pipeline is idempotent if running it multiple times with the same input data produces the exact same output in the target system.

### Why is it important?
1. **Fault Tolerance**: If a pipeline fails halfway, you can safely restart it without worrying about creating duplicate records.
2. **Backfilling**: You can re-run historical data safely without duplicating existing records.

### How to achieve it?
- **In SQL**: Use `INSERT OVERWRITE` instead of `INSERT INTO`. Or use `UPSERT` (Update if exists, Insert if not) based on a primary key.
- **In File Systems**: Overwrite the target directory with the new data instead of appending to it.""",
        "difficulty": "Medium",
        "tags": ["Pipelines", "Idempotency"]
    },
    {
        "id": "data-engineering-49",
        "question": "Normalization vs Denormalization?",
        "answer": """These are two database design techniques.

### 1. Normalization
- **Concept**: The process of organizing data to minimize redundancy by splitting large tables into smaller tables and defining relationships between them.
- **Target**: OLTP (Transactional) systems.
- **Pros**: Saves storage space, ensures data integrity (update in one place), fast inserts/updates.
- **Cons**: Slow read performance for complex queries because many joins are required.

### 2. Denormalization
- **Concept**: The process of adding redundant data to a database to optimize read performance.
- **Target**: OLAP (Analytical) systems like Data Warehouses.
- **Pros**: Fast read queries because fewer joins are required.
- **Cons**: Uses more storage, requires care during updates to maintain consistency.

### Summary
- **Normalize** for writing fast.
- **Denormalize** for reading fast.""",
        "difficulty": "Easy",
        "tags": ["Database", "Modeling"]
    },
    {
        "id": "data-engineering-50",
        "question": "Explain Primary Key, Foreign Key, and Composite Key.",
        "answer": """These are fundamental constraints in relational database design.

### 1. Primary Key (PK)
- A column (or a set of columns) that uniquely identifies each row in a table.
- Cannot contain `NULL` values.
- Only one primary key per table.
- **Example**: `employee_id` in an `Employees` table.

### 2. Foreign Key (FK)
- A column that creates a link between two tables. It points to the Primary Key of another table.
- Enforces referential integrity (cannot add a foreign key value that doesn't exist in the referenced table).
- **Example**: `department_id` in the `Employees` table pointing to `department_id` in the `Departments` table.

### 3. Composite Key
- A primary key that consists of two or more columns to uniquely identify a row.
- Used when a single column is not enough to ensure uniqueness.
- **Example**: In a `Project_Assignments` table, the combination of `employee_id` and `project_id` forms the composite primary key.""",
        "difficulty": "Easy",
        "tags": ["Database", "SQL"]
    }
]

data.extend(new_questions)

with open(filepath, 'w') as f:
    json.dump(data, f, indent=2)

print(f"Successfully appended {len(new_questions)} questions to {filepath}")
