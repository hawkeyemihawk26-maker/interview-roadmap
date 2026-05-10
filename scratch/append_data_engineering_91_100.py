import json
import os

file_path = r"c:\projects\roadmap\scratch\data_engineering_100.json"

new_questions = [
    {
        "id": "data-engineering-91",
        "question": "What is the difference between Data Mesh and Data Fabric architectures?",
        "answer": "**Data Mesh:**\n*   **Concept:** A socio-technical approach that decentralizes data ownership to domain teams (e.g., Finance, Marketing). Data is treated as a product.\n*   **Principles:** Domain ownership, data as a product, self-serve data platform, and federated computational governance.\n*   **Focus:** Organizational and cultural shift, reducing bottlenecks of a central data team.\n\n**Data Fabric:**\n*   **Concept:** A technology-driven approach that creates a unified layer of data access across disparate sources using active metadata, machine learning, and automation.\n*   **Focus:** Technical integration, automating data discovery, governance, and orchestration without necessarily changing organization structure.\n\n**Summary:** Data Mesh is about *people and ownership* (decentralized), while Data Fabric is about *technology and integration* (virtualized/centralized access).",
        "difficulty": "Hard",
        "tags": ["Data Mesh", "Data Fabric", "Architecture"]
    },
    {
        "id": "data-engineering-92",
        "question": "What is FinOps in the context of Data Engineering, and how does it apply to Snowflake or BigQuery?",
        "answer": "FinOps (Financial Operations) is the practice of bringing financial accountability to the variable spend model of cloud computing. In Data Engineering, it means designing pipelines and queries that are cost-aware.\n\n**Application in Snowflake/BigQuery:**\n*   **Snowflake:** Use appropriate warehouse sizes (XS instead of L if not needed), set auto-suspend to 1 minute, use resource monitors to hard-limit credit consumption, and use search optimization service sparingly.\n*   **BigQuery:** Use partitioned and clustered tables to reduce the amount of data scanned (since BQ charges per TB scanned). Use query dry-runs to estimate cost. Use slots (reservation) instead of on-demand pricing for predictable large workloads.\n*   **General:** Tag all resources with cost centers to track who is spending what.",
        "difficulty": "Hard",
        "tags": ["FinOps", "Cost Management", "Snowflake", "BigQuery"]
    },
    {
        "id": "data-engineering-93",
        "question": "Compare Apache Flink and Spark Structured Streaming for stateful stream processing.",
        "answer": "**Apache Flink:**\n*   **Processing Model:** Native streaming (event-at-a-time). Extremely low latency (milliseconds).\n*   **State Management:** Best-in-class state management. Can handle massive state (GBs to TBs) using RocksDB backend. Supports exact-once processing natively.\n*   **Use Case:** Complex event processing, fraud detection, real-time alerting where latency is critical.\n\n**Spark Structured Streaming:**\n*   **Processing Model:** Micro-batching (by default) or continuous processing (experimental). Latency is usually higher (seconds).\n*   **State Management:** Supports stateful operations but can be harder to manage at massive scale compared to Flink.\n*   **Use Case:** ETL pipelines where data arrives in streams but processing can tolerate a few seconds of latency, and where team already knows Spark.",
        "difficulty": "Hard",
        "tags": ["Flink", "Spark", "Streaming", "Stateful"]
    },
    {
        "id": "data-engineering-94",
        "question": "What is Data Observability, and what are its five pillars?",
        "answer": "Data Observability refers to an organization's ability to understand the health and state of its data at any given time. It goes beyond simple testing by monitoring data in production.\n\n**Five Pillars (by Monte Carlo):**\n1.  **Freshness:** Is the data up to date? When was it last updated?\n2.  **Distribution:** Is the data within accepted ranges? Are there anomalies in the values?\n3.  **Volume:** Did we receive the expected amount of data (row count)?\n4.  **Schema:** Did the schema change? Were columns added or dropped?\n5.  **Lineage:** Where did this data come from, and who does it impact if it breaks?\n\nFrameworks like Monte Carlo or Databand automate these checks using ML to detect anomalies without manual threshold setting.",
        "difficulty": "Hard",
        "tags": ["Data Observability", "Monitoring", "Lineage"]
    },
    {
        "id": "data-engineering-95",
        "question": "What is the 'Modern Data Stack' (MDS), and what are its typical components?",
        "answer": "The Modern Data Stack is a collection of cloud-native tools centered around a cloud data warehouse, emphasizing ELT over ETL and modularity.\n\n**Typical Components:**\n*   **Ingestion:** Fivetran, Airbyte (low-code/no-code ingestion).\n*   **Storage/Compute:** Snowflake, BigQuery, Databricks.\n*   **Transformation:** dbt (SQL-based transformation), Coalesce.\n*   **Orchestration:** Airflow, Dagster, Prefect.\n*   **BI/Analytics:** Looker, Tableau, Preset.\n*   **Observability:** Monte Carlo, Elementary.\n*   **Data Catalog:** DataHub, Atlan.\n\n**Key Shift:** Moving from proprietary, monolithic on-prem systems (Informatica + Oracle) to modular, cloud-based, SQL-first tools.",
        "difficulty": "Medium",
        "tags": ["Modern Data Stack", "MDS", "ELT"]
    },
    {
        "id": "data-engineering-96",
        "question": "Explain ELT vs ETL and why cloud data warehouses favored ELT.",
        "answer": "**ETL (Extract, Transform, Load):**\n*   Data is transformed *before* loading into the target system.\n*   Historically used because on-prem databases were expensive and slow; transformations were done in a separate processing engine.\n\n**ELT (Extract, Load, Transform):**\n*   Data is loaded in its raw or semi-processed form into the target system, and transformations are done *inside* the target system using its compute power.\n\n**Why Cloud favored ELT:**\nCloud Data Warehouses (Snowflake, BigQuery) separated compute from storage and offer massive, scalable compute on demand. It is much faster and cheaper to dump data raw and use the warehouse's own distributed SQL engine to transform it than to maintain separate transformation servers.",
        "difficulty": "Medium",
        "tags": ["ETL", "ELT", "Data Warehouse"]
    },
    {
        "id": "data-engineering-97",
        "question": "How do you implement automated Data Lineage in a dbt project?",
        "answer": "dbt (data build tool) has built-in support for data lineage. It generates a Directed Acyclic Graph (DAG) of your models based on the code.\n\n**Implementation:**\n1.  **Use `ref()` function:** Instead of hardcoding table names in SQL (e.g., `FROM analytics.users`), use `FROM {{ ref('stg_users') }}`. This tells dbt that the current model depends on `stg_users`.\n2.  **Use `source()` function:** For raw data, use `FROM {{ source('raw_data', 'clicks') }}`.\n3.  **Generate Docs:** Run `dbt docs generate`. dbt parses the project and creates a visual graph showing how data flows from sources through staging models to final mart tables.\n\nThis documentation can be hosted and shared with analysts to understand data provenance.",
        "difficulty": "Medium",
        "tags": ["dbt", "Lineage", "Documentation"]
    },
    {
        "id": "data-engineering-98",
        "question": "What is the dbt Semantic Layer, and why is it useful?",
        "answer": "The dbt Semantic Layer (formerly Metrics) allows data teams to define metrics (like revenue, churn rate, active users) centrally in dbt, and then query them from various BI tools.\n\n**Why it's useful:**\n*   **Consistency:** Avoids different BI tools calculating the same metric differently (e.g., Tableau says revenue is $1M, Looker says $1.1M because of different SQL logic).\n*   **Single Source of Truth:** Metrics are defined once in YAML files in dbt alongside the transformations.\n*   **Dynamic Aggregation:** BI tools can query metrics at different grains (by day, by region) without the data engineer pre-aggregating everything.",
        "difficulty": "Hard",
        "tags": ["dbt", "Semantic Layer", "Metrics"]
    },
    {
        "id": "data-engineering-99",
        "question": "What is 'Hidden Partitioning' in Apache Iceberg?",
        "answer": "In traditional table formats (like Hive), if you want to partition by date but your data has a timestamp, the data engineer must create a separate `date` column and users must remember to query by that column for performance.\n\n**Apache Iceberg Hidden Partitioning:**\n*   Iceberg handles the relationship between the column and the partition automatically.\n*   You can define a partition transformation (e.g., `days(timestamp_col)`).\n*   **No extra column needed:** Iceberg creates the partitions behind the scenes.\n*   **Query Pruning:** If a user queries `WHERE timestamp_col between '2023-01-01' and '2023-01-02'`, Iceberg automatically knows which partitions to scan. Users don't need to know the partitioning strategy to query efficiently.",
        "difficulty": "Hard",
        "tags": ["Iceberg", "Partitioning"]
    },
    {
        "id": "data-engineering-100",
        "question": "Differentiate between the roles of a Data Engineer, a Data Scientist, and an Analytics Engineer.",
        "answer": "*   **Data Engineer:** Builds and maintains the infrastructure and pipelines to move and store data. Focuses on scalability, reliability, performance, and architecture. (Skills: Python, Spark, Kafka, SQL, Cloud).\n*   **Analytics Engineer:** Sits between DE and Data Scientist. Cleans, transforms, and models data in the warehouse to make it ready for analysis. Focuses on data quality, business logic, and making data self-serve. (Skills: SQL, dbt, software engineering best practices applied to data).\n*   **Data Scientist:** Uses the prepared data to build machine learning models, perform advanced statistical analysis, and find insights. Focuses on predictive modeling and business value. (Skills: Python/R, Statistics, Machine Learning, domain knowledge).",
        "difficulty": "Easy",
        "tags": ["Roles", "Data Engineering", "Data Science"]
    }
]

if os.path.exists(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
else:
    data = []

data.extend(new_questions)

with open(file_path, 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

print(f"Successfully appended {len(new_questions)} questions to {file_path}")
