import json
import os

filepath = 'c:/projects/roadmap/scratch/system_design_100.json'

with open(filepath, 'r') as f:
    data = json.load(f)

new_questions = [
    {
        "id": "system-design-41",
        "question": "What is the Saga Pattern and how does it handle distributed transactions?",
        "answer": """The **Saga Pattern** is a failure management pattern that helps establish consistency in distributed applications and coordinates transactions between multiple microservices to maintain data integrity.

### The Problem
In a microservices architecture, a single business transaction can span multiple services. Traditional ACID transactions (like 2PC) are hard to scale and cause blocking.

### How Saga Works
A Saga is a sequence of local transactions. Each local transaction updates the database and publishes a message or event to trigger the next local transaction in the saga.

If a local transaction fails because it violates a business rule, the saga executes a series of **compensating transactions** that undo the changes that were made by the preceding local transactions.

### Types of Sagas
1. **Choreography**: Each service listens to events and decides what to do next. Decentralized.
2. **Orchestration**: A centralized controller tells the services what to do.

### Visual (Choreography)

```mermaid
graph LR
    O[Order Service] -->|Order Created| P[Payment Service]
    P -->|Payment Success| I[Inventory Service]
    I -->|Inventory Failed| P2[Payment Service - Refund]
    P2 -->|Refunded| O2[Order Service - Cancel]
    style I fill:#ef4444,color:#fff
```""",
        "difficulty": "Hard",
        "tags": [
          "Saga Pattern",
          "Distributed Transactions",
          "Microservices"
        ]
    },
    {
        "id": "system-design-42",
        "question": "Explain CQRS (Command Query Responsibility Segregation).",
        "answer": """**CQRS** stands for Command Query Responsibility Segregation, a pattern that separates read and update operations for a data store.

### Why use it?
In traditional architectures, the same data model is used to query and update a database. This can lead to complex queries and performance issues.

### How it Works
- **Commands**: Change the state of the system (Create, Update, Delete). They do not return data.
- **Queries**: Return data. They do not change the state of the system.

### Benefits
- **Independent Scaling**: Read and write workloads can be scaled independently.
- **Optimized Schemas**: The read database can use a schema optimized for queries (e.g., denormalized), while the write database is optimized for updates.

### Architecture

```mermaid
graph TD
    Client -->|Command| C[Command Service]
    C -->|Write| DB1[(Write DB)]
    DB1 -->|Sync/Events| DB2[(Read DB)]
    Client -->|Query| Q[Query Service]
    Q -->|Read| DB2
    style DB1 fill:#f59e0b,color:#fff
    style DB2 fill:#10b981,color:#fff
```""",
        "difficulty": "Hard",
        "tags": [
          "CQRS",
          "Microservices",
          "Data Modeling"
        ]
    },
    {
        "id": "system-design-43",
        "question": "What is Event Sourcing and how does it relate to CQRS?",
        "answer": """**Event Sourcing** ensures that all changes to application state are stored as a sequence of events.

### How it Works
Instead of storing just the current state of the data in a domain, use an append-only store to record the full series of actions taken on that data.

- Current state is derived by replaying the events.
- Events are immutable.

### Relation to CQRS
Event Sourcing is often combined with CQRS. The event store acts as the write database (Commands), and events are used to update the read database (Queries).

### Benefits
- **Audit Trail**: Perfect history of everything that happened.
- **Time Travel**: Can recreate the state of the system at any point in the past by replaying events up to that point.

### Visual

```mermaid
graph TD
    E1[Account Created] --> E2[Deposited $100]
    E2 --> E3[Withdrew $50]
    E3 -->|Replay| S[Current State: $50]
    style S fill:#10b981,color:#fff
```""",
        "difficulty": "Hard",
        "tags": [
          "Event Sourcing",
          "CQRS",
          "Domain Driven Design"
        ]
    },
    {
        "id": "system-design-44",
        "question": "Compare Database Indexing: B-Tree vs LSM Tree.",
        "answer": """Database indexes are data structures that improve the speed of data retrieval operations.

### 1. B-Tree (B+ Tree)
The most common indexing structure in relational databases (MySQL, PostgreSQL).
- **Structure**: A balanced tree where all data is stored at the leaf nodes.
- **Pros**: Fast reads ($O(\log n)$), good for range queries.
- **Cons**: Slower writes because it requires in-place updates and tree balancing.

### 2. LSM Tree (Log-Structured Merge-Tree)
Used in NoSQL databases optimized for write throughput (Cassandra, LevelDB, RocksDB).
- **Structure**: Writes are appended to an in-memory buffer (MemTable). When full, it is flushed to disk as an SSTable. Background processes merge and compact SSTables.
- **Pros**: Very fast writes ($O(1)$ sequential I/O).
- **Cons**: Slower reads (might need to check multiple SSTables).

### Summary

| Feature | B-Tree | LSM Tree |
| :--- | :--- | :--- |
| **Write Speed** | Slow (Random I/O) | Fast (Sequential I/O) |
| **Read Speed** | Fast | Slower |
| **Storage Overhead**| Less | More (due to compaction) |""",
        "difficulty": "Hard",
        "tags": [
          "Indexing",
          "B-Tree",
          "LSM Tree"
        ]
    },
    {
        "id": "system-design-45",
        "question": "What is the N+1 Query Problem and how do you solve it?",
        "answer": """The **N+1 Query Problem** happens when an application executes $1$ query to fetch a list of objects, and then executes $N$ additional queries to fetch related data for each object.

### Example
You want to list 10 posts and their authors.
1. `SELECT * FROM posts LIMIT 10;` (1 query).
2. For each post: `SELECT * FROM authors WHERE id = post.author_id;` (10 queries).
Total = 11 queries ($N+1$).

### Solutions

#### 1. Eager Loading (JOINs)
Fetch all data in a single query using a JOIN.
- `SELECT * FROM posts JOIN authors ON posts.author_id = authors.id LIMIT 10;`

#### 2. Batch Loading (IN clause)
Fetch the posts, collect author IDs, and fetch authors in one query.
1. `SELECT * FROM posts LIMIT 10;`
2. `SELECT * FROM authors WHERE id IN (1, 2, 3, ...);`

#### 3. GraphQL DataLoader
In GraphQL, use a library like DataLoader to batch and cache requests.

### Impact
Solving this significantly reduces database load and network latency.""",
        "difficulty": "Medium",
        "tags": [
          "N+1 Problem",
          "Database Optimization",
          "ORM"
        ]
    },
    {
        "id": "system-design-46",
        "question": "Explain Database Isolation Levels.",
        "answer": """**Database Isolation Levels** define the degree to which a transaction must be isolated from data modifications made by other transactions.

### The 4 Levels (ANSI SQL Standard)

#### 1. Read Uncommitted
Transactions can read data that has been modified by other transactions but not yet committed.
- **Issue**: Dirty Reads (reading data that might be rolled back).

#### 2. Read Committed
A transaction reads only committed data. This is the default in many databases (PostgreSQL).
- **Issue**: Non-Repeatable Reads (reading the same row twice might yield different results if another transaction committed changes).

#### 3. Repeatable Read
Ensures that if a transaction reads data twice, it gets the same data. Default in MySQL InnoDB.
- **Issue**: Phantom Reads (new rows added by another transaction might appear in a subsequent read).

#### 4. Serializable
The highest isolation level. Transactions are executed in a way that yields the same result as if they were executed serially.
- **Issue**: High contention and performance overhead.

### Summary

| Level | Dirty Read | Non-Repeatable Read | Phantom Read |
| :--- | :--- | :--- | :--- |
| **Read Uncommitted** | Yes | Yes | Yes |
| **Read Committed** | No | Yes | Yes |
| **Repeatable Read** | No | No | Yes |
| **Serializable** | No | No | No |""",
        "difficulty": "Hard",
        "tags": [
          "Database",
          "Transactions",
          "Isolation Levels"
        ]
    },
    {
        "id": "system-design-47",
        "question": "Compare Optimistic vs Pessimistic Locking.",
        "answer": """Both are used to manage concurrent access to data and prevent conflicts.

### 1. Pessimistic Locking
Assumes conflicts will happen. It locks the record when it is read, preventing others from modifying it until the transaction completes.
- **Implementation**: `SELECT ... FOR UPDATE` in SQL.
- **Pros**: Safe, guarantees no conflicts.
- **Cons**: Can cause deadlocks and reduces concurrency (other transactions must wait).
- **Use Case**: High contention, short transactions (e.g., booking a seat).

### 2. Optimistic Locking
Assumes conflicts are rare. It does not lock the record. Instead, it checks if the record has been modified by another transaction before committing.
- **Implementation**: Use a version number or timestamp. `UPDATE table SET value = X, version = version + 1 WHERE id = Y AND version = current_version;`
- **Pros**: High concurrency, no deadlocks.
- **Cons**: If a conflict occurs, the transaction must fail and be retried.
- **Use Case**: Low contention, long-running processes.""",
        "difficulty": "Medium",
        "tags": [
          "Locking",
          "Concurrency",
          "Database"
        ]
    },
    {
        "id": "system-design-48",
        "question": "What is a Write-Ahead Log (WAL)?",
        "answer": """A **Write-Ahead Log (WAL)** is a family of techniques for providing atomicity and durability in database systems.

### How it Works
All modifications are written to a log before they are applied to the actual database files.

1. **Write to Log**: The transaction details are written to the WAL on disk (sequential write, which is fast).
2. **Commit**: The transaction is considered committed once it's in the WAL.
3. **Write to DB**: The actual database pages are updated in memory and lazily written to disk later.

### Why use it?
- **Crash Recovery**: If the database crashes, it can replay the WAL to restore committed transactions that hadn't been written to the database files yet.
- **Performance**: Sequential writes to a log are much faster than random writes to a database file.

### Used in
MySQL (InnoDB Redo Log), PostgreSQL, SQLite, Cassandra.""",
        "difficulty": "Hard",
        "tags": [
          "WAL",
          "Database Durability",
          "Crash Recovery"
        ]
    },
    {
        "id": "system-design-49",
        "question": "How do you generate unique IDs in a Distributed System?",
        "answer": """Generating unique IDs across multiple servers without a central coordinator is a classic system design challenge.

### Solutions

#### 1. UUID (Universally Unique Identifier)
128-bit numbers. Version 4 is random.
- **Pros**: No coordination needed, highly likely to be unique.
- **Cons**: 128 bits is large (hurts DB index performance), not sortable by time.

#### 2. Database Auto-Increment with Step
Each database server generates IDs with a specific step. (e.g., DB1 generates 1, 3, 5... DB2 generates 2, 4, 6...).
- **Pros**: Simple.
- **Cons**: Hard to scale or add new servers.

#### 3. Twitter Snowflake (or similar)
Generates a 64-bit ID composed of:
- **Timestamp** (e.g., 41 bits).
- **Worker ID** (e.g., 10 bits).
- **Sequence number** (e.g., 12 bits).
- **Pros**: 64-bit (compact), sortable by time.
- **Cons**: Requires a system to coordinate worker IDs (like ZooKeeper).

### Summary

| Method | Size | Time Sortable | Coordination |
| :--- | :--- | :--- | :--- |
| **UUID** | 128 bit | No | No |
| **Snowflake** | 64 bit | Yes | Yes (Minimal) |""",
        "difficulty": "Medium",
        "tags": [
          "ID Generation",
          "Distributed Systems",
          "Snowflake"
        ]
    },
    {
        "id": "system-design-50",
        "question": "Deep Dive into Consistent Hashing.",
        "answer": """**Consistent Hashing** is a special kind of hashing such that when a hash table is resized, only $K/n$ keys need to be remapped on average, where $K$ is the number of keys, and $n$ is the number of slots.

### The Problem with Modulo Hashing
In traditional hashing (`hash(key) % n`), if you add or remove a server ($n$ changes), almost all keys map to a different server. This causes a massive cache miss storm.

### How Consistent Hashing Works
1. **The Ring**: Imagine the hash output range is mapped to a circle (ring).
2. **Server Placement**: Servers are hashed and placed on the ring.
3. **Key Placement**: Keys are hashed and placed on the ring.
4. **Lookup**: To find which server holds a key, go clockwise from the key until you find a server.

### Virtual Nodes
To prevent uneven distribution (hotspots), each physical server is represented by multiple "virtual nodes" on the ring.

### Use Cases
- Distributed Caches (Memcached).
- Distributed Databases (Cassandra, DynamoDB).

### Visual

```mermaid
graph TD
    subgraph Hash Ring
    K1((Key 1)) -->|Clockwise| S1((Server 1))
    K2((Key 2)) -->|Clockwise| S2((Server 2))
    end
```""",
        "difficulty": "Hard",
        "tags": [
          "Consistent Hashing",
          "Load Balancing",
          "Distributed Cache"
        ]
    }
]

data.extend(new_questions)

with open(filepath, 'w') as f:
    json.dump(data, f, indent=2)

print(f"Appended {len(new_questions)} questions. Total: {len(data)}")
