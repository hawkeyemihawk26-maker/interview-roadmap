import json
import os

filepath = 'c:/projects/roadmap/scratch/system_design_100.json'

with open(filepath, 'r') as f:
    data = json.load(f)

new_questions = [
    {
        "id": "system-design-31",
        "question": "What are the common Cache Eviction Policies?",
        "answer": """**Cache Eviction Policies** determine which items to remove from the cache when it becomes full.

### Common Policies

#### 1. LRU (Least Recently Used)
Discards the least recently accessed items first. This is the most common policy as it assumes items accessed recently are likely to be accessed again soon.
- **Implementation**: Usually with a doubly linked list and a hash map.

#### 2. LFU (Least Frequently Used)
Counts how often an item is needed. Those that are used least often are discarded first.
- **Use Case**: Good for static content that is accessed consistently.

#### 3. FIFO (First In, First Out)
The cache evicts the blocks in the order they were added, without regard to how often or how many times they were accessed before.

#### 4. Random Eviction
Randomly selects a candidate item and discards it to make space. Very low overhead.

### Comparison

| Policy | Complexity | Best For |
| :--- | :--- | :--- |
| **LRU** | Medium | General purpose, temporal locality |
| **LFU** | High | Frequency-based access patterns |
| **FIFO** | Low | Simple buffers |
| **Random** | Very Low | High-throughput systems with low memory |""",
        "difficulty": "Medium",
        "tags": [
          "Caching",
          "Eviction Policies",
          "LRU"
        ]
    },
    {
        "id": "system-design-32",
        "question": "Explain Cache Writing Policies: Write-Through, Write-Around, and Write-Back.",
        "answer": """**Cache Writing Policies** determine how data is written to the cache and the main memory (database).

### 1. Write-Through Cache
Data is written to the cache and the database simultaneously.
- **Pros**: Data is always consistent between cache and DB.
- **Cons**: High latency for write operations because it must write to both.

### 2. Write-Around Cache
Data is written directly to the database, bypassing the cache.
- **Pros**: Prevents cache from being flooded with write data that might not be read soon.
- **Cons**: A read for recently written data will result in a cache miss.

### 3. Write-Back (Write-Behind) Cache
Data is written to the cache only. The write to the database is done asynchronously later.
- **Pros**: Very fast writes.
- **Cons**: Risk of data loss if the cache fails before data is written to the DB.

### Summary

| Policy | Write Speed | Consistency | Data Loss Risk |
| :--- | :--- | :--- | :--- |
| **Write-Through** | Slow | High | Low |
| **Write-Around** | Medium | High | Low |
| **Write-Back** | Fast | Low (Temp) | High |""",
        "difficulty": "Medium",
        "tags": [
          "Caching",
          "Write Policies",
          "Database"
        ]
    },
    {
        "id": "system-design-33",
        "question": "What is Database Replication and what are its types?",
        "answer": """**Database Replication** is the process of sharing information so as to ensure consistency between redundant resources, such as software or hardware components, to improve reliability, fault-tolerance, or accessibility.

### Types of Replication

#### 1. Master-Slave (Leader-Follower) Replication
All writes go to the Master. Reads can go to the Master or any Slave. Slaves replicate data from the Master.
- **Pros**: Good for read-heavy workloads.
- **Cons**: If Master goes down, writes are blocked until a new Master is elected.

#### 2. Multi-Master (Leader-Leader) Replication
Writes can go to any Master node. Changes are propagated to other Masters.
- **Pros**: High write availability.
- **Cons**: Complex conflict resolution if the same data is modified on different masters.

#### 3. Peer-to-Peer (Leaderless) Replication
Any node can accept reads and writes. Nodes coordinate to ensure data consistency (e.g., Cassandra).

### Architecture (Master-Slave)

```mermaid
graph TD
    Client[Client] -->|Write| M[Master DB]
    Client -->|Read| S1[Slave 1]
    Client -->|Read| S2[Slave 2]
    M -->|Replicate| S1
    M -->|Replicate| S2
    style M fill:#f59e0b,color:#fff
    style S1 fill:#10b981,color:#fff
    style S2 fill:#10b981,color:#fff
```""",
        "difficulty": "Medium",
        "tags": [
          "Database",
          "Replication",
          "High Availability"
        ]
    },
    {
        "id": "system-design-34",
        "question": "Deep Dive into CAP Theorem.",
        "answer": """The **CAP Theorem** states that a distributed computer system cannot simultaneously provide all three of the following guarantees:

1. **C**onsistency: Every read receives the most recent write or an error.
2. **A**vailability: Every request receives a (non-error) response, without the guarantee that it contains the most recent write.
3. **P**artition Tolerance: The system continues to operate despite an arbitrary number of messages being dropped (or delayed) by the network between nodes.

### The Trade-off
In the presence of a network partition, one must choose between Consistency and Availability.

- **CP (Consistency + Partition Tolerance)**: Sacrifices availability. If a partition occurs, the system will return an error or time out to ensure consistency.
- **AP (Availability + Partition Tolerance)**: Sacrifices consistency. If a partition occurs, the system will return the best available data, even if it's stale.

### Visual

```mermaid
graph TD
    subgraph CAP
    C[Consistency] --- A[Availability]
    A --- P[Partition Tolerance]
    P --- C
    end
    Note over C,A: Not possible in distributed systems with network risks
```
*Note: CA systems are only possible on a single node or a perfect network.*""",
        "difficulty": "Medium",
        "tags": [
          "CAP Theorem",
          "Consistency",
          "Availability"
        ]
    },
    {
        "id": "system-design-35",
        "question": "What is the PACELC Theorem?",
        "answer": """The **PACELC Theorem** is an extension to the CAP theorem. It states that in case of network partitioning (P), one must choose between availability (A) and consistency (C) (as per the CAP theorem).

**E**lse (E), even when the system is running normally in the absence of partitions, one must choose between **L**atency (L) and **C**onsistency (C).

### Breakdown
- **P + A**: Availability over Consistency during partition.
- **P + C**: Consistency over Availability during partition.
- **E + L**: Latency over Consistency during normal operation (fast reads/writes, might be stale).
- **E + C**: Consistency over Latency during normal operation (wait for replication).

### Examples
- **DynamoDB**: Can be configured as AP/EL (eventual consistency) or CP/EC (strong consistency).
- **Cassandra**: AP/EL.
- **BigTable**: CP/EC.""",
        "difficulty": "Hard",
        "tags": [
          "PACELC Theorem",
          "Distributed Systems",
          "Database"
        ]
    },
    {
        "id": "system-design-36",
        "question": "What is a Bloom Filter and where is it used?",
        "answer": """A **Bloom Filter** is a space-efficient probabilistic data structure that is used to test whether an element is a member of a set.

### Characteristics
- **No False Negatives**: If it says an item is not in the set, it definitely is not.
- **Possible False Positives**: If it says an item is in the set, it might be.
- **Space Efficient**: Uses much less memory than a hash set.
- **No Deletion**: You cannot remove an item (unless using a Counting Bloom Filter).

### How it Works
It uses a bit array and multiple hash functions. When an item is added, the hash functions calculate positions in the bit array and set them to 1. To query, check if all those positions are 1.

### Use Cases
- **Database Query Reduction**: Check if a row exists before doing a disk read (used in Cassandra, BigTable).
- **Spam Filtering**: Check if an email sender is in a blocklist.
- **Web Crawlers**: Avoid re-crawling URLs.""",
        "difficulty": "Hard",
        "tags": [
          "Bloom Filter",
          "Probabilistic Data Structures",
          "Cassandra"
        ]
    },
    {
        "id": "system-design-37",
        "question": "What is HyperLogLog and what is its main use case?",
        "answer": """**HyperLogLog (HLL)** is a probabilistic data structure used to estimate the cardinality of a set (the number of unique elements).

### Why use it?
Counting unique items (like daily active users or unique visitors) in a large dataset requires a lot of memory if you store every ID. HLL can estimate the count with 99% accuracy using a tiny, fixed amount of memory (e.g., 12KB).

### How it Works
It is based on the observation that the cardinality of a multiset of uniformly distributed random numbers can be estimated by calculating the maximum number of leading zeros in the binary representation of the numbers in the set.

### Use Cases
- Counting unique users on a website (Google Analytics).
- Counting unique queries in a search engine.
- Redis has a built-in `PFADD` and `PFCOUNT` command for HLL.""",
        "difficulty": "Hard",
        "tags": [
          "HyperLogLog",
          "Cardinality Estimation",
          "Big Data"
        ]
    },
    {
        "id": "system-design-38",
        "question": "What are Merkle Trees and how are they used in Distributed Systems?",
        "answer": """A **Merkle Tree** (or hash tree) is a tree in which every leaf node is labelled with the cryptographic hash of a data block, and every non-leaf node is labelled with the cryptographic hash of the labels of its child nodes.

### Benefits
- **Efficient Verification**: Allows checking whether a specific data block is part of the tree without downloading the whole tree.
- **Data Integrity**: Any change in the data blocks will propagate up and change the root hash.

### Use Cases
- **Blockchain (Bitcoin, Ethereum)**: To store transactions in blocks efficiently.
- **Git**: To track file changes.
- **Cassandra**: For anti-entropy (detecting inconsistencies between replicas).

### Visual

```mermaid
graph TD
    Root[Root Hash: H(1+2)] --> H1[Hash 1: H(Data1)]
    Root --> H2[Hash 2: H(Data2)]
    H1 --> D1[Data Block 1]
    H2 --> D2[Data Block 2]
    style Root fill:#ef4444,color:#fff
```""",
        "difficulty": "Hard",
        "tags": [
          "Merkle Tree",
          "Hashing",
          "Data Integrity"
        ]
    },
    {
        "id": "system-design-39",
        "question": "Compare Distributed Message Queues: Kafka vs RabbitMQ.",
        "answer": """Both are used to pass messages between systems, but they are designed for different use cases.

### RabbitMQ (Message Broker)
- **Model**: Push model (broker pushes to consumers).
- **Persistence**: Messages are usually deleted after being consumed.
- **Routing**: Complex routing capabilities with exchanges.
- **Best For**: Real-time processing, complex routing, when messages must be processed exactly once and in order.

### Kafka (Distributed Streaming Platform)
- **Model**: Pull model (consumers pull from broker).
- **Persistence**: Messages are stored on disk and can be replayed.
- **Scalability**: High throughput, designed for big data.
- **Best For**: Log aggregation, stream processing, event sourcing.

### Comparison

| Feature | RabbitMQ | Kafka |
| :--- | :--- | :--- |
| **Throughput** | Medium | Very High |
| **Message Retention** | Deleted after ack | Retained for configured time |
| **Smart Broker / Dumb Consumer** | Yes | No (Consumer tracks offset) |""",
        "difficulty": "Hard",
        "tags": [
          "Message Queues",
          "Kafka",
          "RabbitMQ"
        ]
    },
    {
        "id": "system-design-40",
        "question": "Explain the MapReduce Concept.",
        "answer": """**MapReduce** is a programming model and an associated implementation for processing and generating big data sets with a parallel, distributed algorithm on a cluster.

### Two Main Functions

#### 1. Map
Takes a set of data and converts it into another set of data, where individual elements are broken down into tuples (key/value pairs).
- *Example*: Counting words in a document. `(word, 1)`.

#### 2. Reduce
Takes the output from a map as an input and combines those data tuples into a smaller set of tuples.
- *Example*: Summing up the counts for each word.

### Workflow

```mermaid
graph TD
    Input[Large Dataset] --> Split[Split into Chunks]
    Split --> Map[Map Function]
    Map --> Shuffle[Shuffle & Sort by Key]
    Shuffle --> Reduce[Reduce Function]
    Reduce --> Output[Final Result]
    style Map fill:#f59e0b,color:#fff
    style Reduce fill:#10b981,color:#fff
```

### Use Case
Processing web logs, building search indexes, data analytics on massive datasets (Hadoop).""" ,
        "difficulty": "Medium",
        "tags": [
          "MapReduce",
          "Big Data",
          "Parallel Processing"
        ]
    }
]

data.extend(new_questions)

with open(filepath, 'w') as f:
    json.dump(data, f, indent=2)

print(f"Appended {len(new_questions)} questions. Total: {len(data)}")
