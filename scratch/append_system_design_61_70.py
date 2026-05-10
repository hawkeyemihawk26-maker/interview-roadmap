import json
import os

filepath = 'c:/projects/roadmap/scratch/system_design_100.json'

with open(filepath, 'r') as f:
    data = json.load(f)

new_questions = [
    {
        "id": "system-design-61",
        "question": "Compare Synchronous vs Asynchronous Communication in Microservices.",
        "answer": """Microservices can communicate in two main ways: synchronously or asynchronously.

### 1. Synchronous Communication
The client sends a request and waits for a response from the service.
- **Protocol**: Usually HTTP/REST or gRPC.
- **Pros**: Simple to understand, immediate response.
- **Cons**: Tight coupling, can cause cascading failures (if one service is slow, all are slow).

### 2. Asynchronous Communication
The client sends a message to a broker and does not wait for an immediate response.
- **Protocol**: Message queues (RabbitMQ, Kafka).
- **Pros**: Loose coupling, high resilience (services can fail without affecting others immediately).
- **Cons**: Complex to implement, eventual consistency.

### Summary

| Feature | Synchronous | Asynchronous |
| :--- | :--- | :--- |
| **Coupling** | Tight | Loose |
| **Performance** | Blocked | Non-blocked |
| **Failure Handling** | Hard | Easier |""",
        "difficulty": "Easy",
        "tags": [
          "Microservices",
          "Communication",
          "Asynchronous"
        ]
    },
    {
        "id": "system-design-62",
        "question": "What is a Service Mesh and why is it used?",
        "answer": """A **Service Mesh** is a dedicated infrastructure layer for handling service-to-service communication, responsible for the reliable delivery of requests.

### Why use it?
In a large microservices system, managing communication, security, and observability becomes complex. Hardcoding these in every service is a bad idea.

### How it Works
It uses a **Sidecar Proxy** deployed alongside each service instance. All traffic goes through these proxies.

### Key Features
1. **Traffic Management**: Load balancing, dynamic routing, retries, circuit breaking.
2. **Security**: Mutual TLS (mTLS) between services.
3. **Observability**: Metrics, logs, and tracing.

### Popular Implementations
- **Istio**.
- **Linkerd**.
- **Consul Connect**.

### Architecture

```mermaid
graph LR
    S1[Service A] --> P1[Proxy A]
    P1 --> P2[Proxy B]
    P2 --> S2[Service B]
    subgraph Service Mesh
    P1
    P2
    end
```""",
        "difficulty": "Hard",
        "tags": [
          "Service Mesh",
          "Istio",
          "Microservices"
        ]
    },
    {
        "id": "system-design-63",
        "question": "What is Backpressure in Streaming Systems?",
        "answer": """**Backpressure** is a resistance or force opposing the desired flow of data in a software system.

### The Problem
In a streaming system, a fast producer might send data faster than a slow consumer can process it. Without backpressure, the consumer might run out of memory and crash.

### How to handle it
1. **Buffer**: Store excess data in a buffer. If the buffer fills up, we still need another strategy.
2. **Drop**: Discard data that cannot be processed.
3. **Control Producer**: Signal the producer to slow down. This is the ideal solution.

### Analogy
Imagine a funnel. If you pour water too fast, it overflows. Backpressure is the signal to stop pouring until the funnel drains.""",
        "difficulty": "Medium",
        "tags": [
          "Backpressure",
          "Streaming",
          "System Resilience"
        ]
    },
    {
        "id": "system-design-64",
        "question": "What is Database Federation?",
        "answer": """**Database Federation** is a type of meta-database management system which transparently maps multiple autonomous database systems into a single federated database.

### How it Works
Instead of moving all data to a single central database, a federated system queries data where it lives. A central "federator" receives the query, splits it, sends parts to the respective databases, and combines the results.

### Pros
- No need to replicate or move data.
- Leverages existing systems.

### Cons
- Complex queries can be very slow (cross-database JOINs).
- Query optimization is hard.

### Use Case
Integrating data from different departments that use different database systems without creating a massive central data warehouse immediately.""",
        "difficulty": "Hard",
        "tags": [
          "Database Federation",
          "Data Integration",
          "Architecture"
        ]
    },
    {
        "id": "system-design-65",
        "question": "Sharding vs Partitioning: What is the difference?",
        "answer": """Both terms refer to breaking a large database into smaller parts, but they are often used in slightly different contexts.

### Partitioning
Usually refers to splitting a table within the **same database server**.
- **Vertical Partitioning**: Splitting columns (e.g., moving large text blobs to another table).
- **Horizontal Partitioning**: Splitting rows based on a criteria (e.g., by date).

### Sharding
Usually refers to splitting data across **multiple database servers**.
- Sharding is a form of horizontal partitioning where the partitions are placed on separate machines.

### Summary
- **Partitioning**: Same server.
- **Sharding**: Different servers.""",
        "difficulty": "Medium",
        "tags": [
          "Sharding",
          "Partitioning",
          "Database"
        ]
    },
    {
        "id": "system-design-66",
        "question": "What is the Hotspot Problem in Sharding and how do you mitigate it?",
        "answer": """The **Hotspot Problem** (or celebrity problem) occurs when a specific shard receives a disproportionately high amount of traffic compared to others.

### Example
If you shard by `user_id` and a celebrity with millions of followers is on Shard 1, Shard 1 will be overwhelmed while others are idle.

### Mitigation Strategies
1. **Compound Sharding Key**: Combine the key with another attribute (e.g., `user_id + date`).
2. **Salting**: Append a random number to the key to distribute it across shards. (e.g., `user_id_1`, `user_id_2`).
3. **Move Data**: Dynamically move busy keys to less busy shards (complex).""",
        "difficulty": "Hard",
        "tags": [
          "Sharding",
          "Hotspot",
          "Database Scale"
        ]
    },
    {
        "id": "system-design-67",
        "question": "What are the core Redis Data Structures and their use cases?",
        "answer": """Redis is not just a cache; it is a data structure store.

### Core Structures
1. **Strings**: Simple key-value. Good for caching HTML fragments, session data.
2. **Hashes**: Maps between string fields and string values. Good for representing objects (e.g., User profiles).
3. **Lists**: Lists of strings, sorted by insertion order. Good for message queues.
4. **Sets**: Unordered collection of unique strings. Good for tracking unique items (e.g., unique IPs).
5. **Sorted Sets (ZSET)**: Similar to Sets but every member is associated with a score. Good for leaderboards.

### Summary Table

| Structure | Best For |
| :--- | :--- |
| **Strings** | Simple caching |
| **Hashes** | Object representation |
| **Lists** | Queues |
| **Sorted Sets**| Leaderboards |""",
        "difficulty": "Medium",
        "tags": [
          "Redis",
          "Data Structures",
          "Caching"
        ]
    },
    {
        "id": "system-design-68",
        "question": "Explain Cache Penetration, Cache Breakdown, and Cache Avalanche.",
        "answer": """These are three common problems in high-concurrency caching systems.

### 1. Cache Penetration
Queries for data that **does not exist** in the DB or cache. Since it's not in the cache, every query goes to the DB, potentially overloading it.
- **Fix**: Cache the empty result (with short TTL) or use a **Bloom Filter**.

### 2. Cache Breakdown (Hotspot Invalid)
A **hot key** (very popular) expires. At that exact moment, many concurrent requests find it missing and all hit the DB to reload it.
- **Fix**: Use mutex locks (only one request goes to DB, others wait) or set keys to never expire (update manually).

### 3. Cache Avalanche
A large number of keys **expire at the same time** or the cache goes down. All requests fall through to the DB.
- **Fix**: Add random jitter to expiration times (TTL), or use a highly available cache cluster.""",
        "difficulty": "Hard",
        "tags": [
          "Caching",
          "Cache Issues",
          "Database Protection"
        ]
    },
    {
        "id": "system-design-69",
        "question": "Read-Through Cache vs Write-Through Cache: What is the difference?",
        "answer": """These are two different strategies for loading and writing data to a cache.

### Read-Through Cache
The application asks the cache for data. If it's a miss, the **cache** loads data from the DB, caches it, and returns it to the app.
- The application doesn't know about the DB.

### Write-Through Cache
The application writes to the cache. The **cache** then writes to the DB immediately.
- Ensures data consistency but adds latency to writes.

### Summary
- **Read-Through**: Cache loads on read miss.
- **Write-Through**: Cache writes to DB on write.""",
        "difficulty": "Medium",
        "tags": [
          "Caching Strategies",
          "Read-Through",
          "Write-Through"
        ]
    },
    {
        "id": "system-design-70",
        "question": "What is Database Connection Pooling and why is it used?",
        "answer": """**Database Connection Pooling** is a technique used to share server resources among requesting clients.

### The Problem
Creating a new database connection for every request is expensive (TCP handshake, auth, memory allocation). It can slow down the app and overwhelm the DB.

### How it Works
A pool of database connections is created and maintained. When the app needs to query, it "borrows" a connection from the pool, uses it, and returns it.

### Benefits
- **Performance**: Reusing connections is much faster.
- **Resource Management**: Limits the maximum number of connections to the database, preventing it from crashing.

### Analogy
Instead of buying a new car every time you need to go to the store, you use a taxi or a car-sharing service.""" ,
        "difficulty": "Easy",
        "tags": [
          "Database",
          "Connection Pooling",
          "Performance"
        ]
    }
]

data.extend(new_questions)

with open(filepath, 'w') as f:
    json.dump(data, f, indent=2)

print(f"Appended {len(new_questions)} questions. Total: {len(data)}")
