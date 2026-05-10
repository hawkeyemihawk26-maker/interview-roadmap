import json
import os

file_path = r"c:\projects\roadmap\scratch\data_engineering_100.json"

new_questions = [
    {
        "id": "data-engineering-81",
        "question": "What are Vector Databases, and why are they important for modern Data Engineering in the context of Generative AI?",
        "answer": "Vector databases (e.g., Pinecone, Milvus, Qdrant, Chroma) are designed to store, index, and query high-dimensional vector embeddings. In Generative AI and LLM applications, data engineers convert unstructured data (text, images) into vectors using embedding models.\n\n**Key Features:**\n*   **Similarity Search:** They use algorithms like HNSW (Hierarchical Navigable Small World) to find vectors close to a query vector (k-NN), rather than exact keyword matches.\n*   **RAG Support:** They are the core of Retrieval-Augmented Generation (RAG) pipelines, providing context to LLMs.\n\n**Data Engineering Role:** Data engineers must build pipelines that chunk documents, generate embeddings via APIs or local models, and upsert them into vector DBs in real-time or batch.",
        "difficulty": "Hard",
        "tags": ["Vector Databases", "GenAI", "LLM", "RAG"]
    },
    {
        "id": "data-engineering-82",
        "question": "How do you implement Data Quality checks in a pipeline using Great Expectations or similar frameworks?",
        "answer": "Data quality is critical in DE. Frameworks like Great Expectations allow you to define 'Expectations' (assertions about your data) and validate data against them.\n\n**Implementation Steps:**\n1.  **Connect to Data:** Define data sources (Pandas, Spark, SQL).\n2.  **Create Expectations:** Define rules like `expect_column_values_to_not_be_null`, `expect_column_values_to_be_between`, or `expect_table_row_count_to_be_between`.\n3.  **Validate:** Run the validation operator on new batches of data.\n4.  **Review Results:** Generate Data Docs (HTML reports) and trigger alerts (Slack/Email) if validation fails.\n\n**Integration:** This is usually integrated as a task in Airflow or Prefect right after data extraction or transformation.",
        "difficulty": "Medium",
        "tags": ["Data Quality", "Great Expectations", "Testing"]
    },
    {
        "id": "data-engineering-83",
        "question": "What are the best practices for Cost Optimization in a Big Data environment like Databricks or AWS EMR?",
        "answer": "Cost optimization requires a mix of architecture design and operational discipline.\n\n**Best Practices:**\n*   **Spot Instances:** Use Spot instances for task nodes in EMR or worker nodes in Databricks for non-critical workloads.\n*   **Auto-scaling:** Configure aggressive auto-scaling to terminate idle nodes.\n*   **Compute/Storage Separation:** Store data in S3/ADLS and use compute only when needed.\n*   **Cluster Sizing:** Right-size clusters based on workload profiling. Avoid over-provisioning.\n*   **Idle Termination:** Set auto-termination timeouts for interactive clusters.\n*   **Data Lifecycle:** Use S3 Glacier for archival data.\n*   **Query Optimization:** Optimize Spark jobs (avoid shuffles, use broadcast joins) to reduce compute time.",
        "difficulty": "Hard",
        "tags": ["Cost Optimization", "Databricks", "AWS EMR", "Cloud"]
    },
    {
        "id": "data-engineering-84",
        "question": "How do you handle GDPR/CCPA compliance in a Data Lake (e.g., 'Right to be Forgotten')?",
        "answer": "Handling the 'Right to be Forgotten' (deleting a specific user's data) in a traditional immutable Data Lake (S3/HDFS) is difficult because files are large and rewriting them is expensive.\n\n**Solutions:**\n1.  **Lakehouse Formats (Delta/Iceberg):** These formats support ACID transactions and allow running `DELETE FROM table WHERE user_id = X` efficiently by rewriting only the affected data files.\n2.  **Pseudonymization:** Store user PII in a secure lookup table and use pseudonyms in the data lake. To delete a user, delete only the key in the lookup table, making the data lake data anonymous.\n3.  **Partitioning:** If data is partitioned by date, and retention policies allow, dropping old partitions can help, but doesn't solve specific user deletion requests.",
        "difficulty": "Hard",
        "tags": ["GDPR", "Compliance", "Delta Lake", "Iceberg"]
    },
    {
        "id": "data-engineering-85",
        "question": "Explain Schema Evolution in Avro and how it supports Backward and Forward Compatibility.",
        "answer": "Apache Avro is a row-based data serialization system that relies on schemas. When schemas change (evolve), Avro handles it gracefully if rules are followed.\n\n*   **Backward Compatibility:** Code written with the new schema can read data written with the old schema. (e.g., Adding a field with a default value).\n*   **Forward Compatibility:** Code written with the old schema can read data written with the new schema. (e.g., Deleting a field that had a default value).\n*   **Full Compatibility:** Both backward and forward compatible.\n\n**How it works:** Avro stores the schema with the data. When reading, Avro resolves differences between the reader's schema and the writer's schema by using default values and ignoring unknown fields.",
        "difficulty": "Hard",
        "tags": ["Avro", "Schema Evolution", "Serialization"]
    },
    {
        "id": "data-engineering-86",
        "question": "What is a Recursive CTE in SQL, and when would you use it in Data Engineering?",
        "answer": "A Recursive Common Table Expression (CTE) is a query that references itself. It is used to traverse hierarchical or tree-structured data.\n\n**Structure:**\nIt consists of an **Anchor member** (the base case) and a **Recursive member** (the step that references the CTE), combined with a `UNION` or `UNION ALL`.\n\n**Use Cases in DE:**\n*   **Organizational Hierarchies:** Finding all employees under a manager.\n*   **Bill of Materials (BOM):** Exploding parts and sub-parts in manufacturing.\n*   **Graph Traversal:** Finding paths between nodes in a network stored in a relational DB.\n*   **Generating Sequences:** Creating a range of dates or numbers on the fly.",
        "difficulty": "Medium",
        "tags": ["SQL", "CTE", "Recursive"]
    },
    {
        "id": "data-engineering-87",
        "question": "What is the purpose of a Data Catalog (e.g., Apache Atlas, Amundsen, DataHub)?",
        "answer": "A Data Catalog is a centralized metadata repository that helps organizations find, understand, and trust their data.\n\n**Key Functions:**\n*   **Search and Discovery:** Google-like search for datasets, tables, and columns.\n*   **Data Lineage:** Visualizing how data flows from source to destination.\n*   **Data Profiling:** Showing statistics about columns (null counts, distributions).\n*   **Tagging and Classification:** Marking data as PII, sensitive, or by domain.\n*   **Collaboration:** Allowing users to comment on and rate datasets.\n\nIt bridges the gap between data producers (engineers) and data consumers (analysts, scientists).",
        "difficulty": "Medium",
        "tags": ["Data Catalog", "Metadata", "Lineage"]
    },
    {
        "id": "data-engineering-88",
        "question": "Compare Data Lake, Data Warehouse, and Lakehouse architectures.",
        "answer": "**Data Lake:**\n*   Stores raw data (structured, semi-structured, unstructured) in native formats.\n*   Highly scalable, low cost.\n*   Lacks ACID transactions and good performance for BI.\n\n**Data Warehouse:**\n*   Stores processed, structured data optimized for SQL queries and BI.\n*   High performance, supports ACID transactions.\n*   Expensive, hard to scale for unstructured data.\n\n**Lakehouse (Modern Approach):**\n*   Combines the best of both: ACID transactions and BI performance on top of low-cost object storage (like a Data Lake).\n*   Uses formats like Delta Lake or Iceberg.\n*   Supports both ML (via file access) and BI (via SQL).",
        "difficulty": "Medium",
        "tags": ["Architecture", "Data Lake", "Data Warehouse", "Lakehouse"]
    },
    {
        "id": "data-engineering-89",
        "question": "What is a Feature Store in Machine Learning operations (MLOps), and how does it relate to Data Engineering?",
        "answer": "A Feature Store is a centralized repository for storing, sharing, and serving machine learning features (processed data used by models).\n\n**Components:**\n*   **Offline Store:** Stores historical features for model training (usually in a Data Lake/Warehouse).\n*   **Online Store:** Serves the latest features with low latency for real-time inference (usually in Redis or DynamoDB).\n\n**Data Engineering Role:** Data engineers build the pipelines that feed the Feature Store. They must ensure that the transformation logic used for batch training (offline) is identical to the logic used for real-time serving (online) to avoid 'training-serving skew'.",
        "difficulty": "Hard",
        "tags": ["Feature Store", "MLOps", "Machine Learning"]
    },
    {
        "id": "data-engineering-90",
        "question": "What are the main differences between Delta Lake, Apache Iceberg, and Apache Hudi?",
        "answer": "All three are open-source table formats that bring ACID transactions to data lakes, but they have different strengths:\n\n*   **Delta Lake:** Created by Databricks. Deep integration with Spark. Very fast for batch and streaming. Uses a transaction log (JSON). Now fully open-sourced (Delta 3.0).\n*   **Apache Iceberg:** Created by Netflix. Engine-agnostic (works great with Spark, Trino, Flink). Excellent for huge tables. Tracks data at the file level rather than directory level. Great schema evolution.\n*   **Apache Hudi:** Created by Uber. Optimized for near-real-time upserts and incremental processing. Supports 'Merge on Read' and 'Copy on Write'. Best for heavy write/update workloads with low latency requirements.",
        "difficulty": "Hard",
        "tags": ["Table Formats", "Iceberg", "Delta Lake", "Hudi"]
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
