import json
import os

filepath = 'c:/projects/roadmap/scratch/system_design_100.json'

with open(filepath, 'r') as f:
    data = json.load(f)

new_questions = [
    {
        "id": "system-design-21",
        "question": "Explain Eventual Consistency vs Strong Consistency in Distributed Systems.",
        "answer": """**Consistency Models** define the rules for how data updates are visible to different nodes in a distributed system.

### 1. Strong Consistency
After an update completes, any subsequent access will return the updated value. It feels like operating on a single node.
- **Pros**: Easy to reason about, no stale data.
- **Cons**: High latency, reduced availability (violates CAP theorem if network partitions occur).
- **Protocols**: Paxos, Raft, 2PC (Two-Phase Commit).

### 2. Eventual Consistency
If no new updates are made to a given piece of data, eventually all accesses will return the last updated value.
- **Pros**: Low latency, high availability.
- **Cons**: Temporary stale data, complex conflict resolution.
- **Examples**: DNS, Amazon DynamoDB, Cassandra.

### Comparison

| Feature | Strong Consistency | Eventual Consistency |
| :--- | :--- | :--- |
| **Consistency** | High | Low (Temporarily) |
| **Availability** | Low | High |
| **Latency** | High | Low |
| **Use Case** | Financial transactions | Social media feeds, counts |

### Visualizing Consistency

```mermaid
sequenceDiagram
    participant C as Client
    participant N1 as Node 1 (Leader)
    participant N2 as Node 2 (Follower)
    
    C->>N1: Write(X=1)
    Note over N1,N2: Replication Delay
    C->>N2: Read(X)
    Note over N2: Eventual: returns 0<br/>Strong: blocks or returns 1
    N1->>N2: Replicate(X=1)
    C->>N2: Read(X)
    Note over N2: Now returns 1
```""",
        "difficulty": "Medium",
        "tags": [
          "Consistency",
          "CAP Theorem",
          "Distributed Systems"
        ]
    },
    {
        "id": "system-design-22",
        "question": "How does a Content Delivery Network (CDN) work and when to use it?",
        "answer": """A **Content Delivery Network (CDN)** is a geographically distributed network of proxy servers and their data centers.

### How it Works
The goal is to provide high availability and performance by distributing the service spatially relative to end-users.

1. **User requests** content (e.g., an image or video).
2. **DNS** routes the request to the closest CDN edge server.
3. If the edge server has the content **cached** (Cache Hit), it serves it immediately.
4. If not (Cache Miss), the edge server fetches it from the **Origin Server**, caches it, and serves it.

### Architecture

```mermaid
graph LR
    U[User in Asia] -->|Request| E1[Edge Server Asia]
    U2[User in US] -->|Request| E2[Edge Server US]
    E1 -->|Cache Miss| O[Origin Server]
    E2 -->|Cache Hit| E2
    style O fill:#f59e0b,color:#fff
    style E2 fill:#10b981,color:#fff
```

### Types of CDNs
- **Push CDN**: Origin server pushes content to the CDN. Good for static content that changes infrequently.
- **Pull CDN**: CDN pulls content from the origin when requested. Good for dynamic content or large catalogs.

### Use Cases
- Serving static assets (JS, CSS, Images).
- Video streaming (Netflix, YouTube).
- Reducing load on origin servers.""",
        "difficulty": "Easy",
        "tags": [
          "CDN",
          "Caching",
          "Edge Computing"
        ]
    },
    {
        "id": "system-design-23",
        "question": "What are the common Database Sharding Strategies?",
        "answer": """**Database Sharding** is a type of horizontal partitioning that splits a large database into smaller, faster, more easily managed parts called data shards.

### Strategies

#### 1. Algorithmic (Hash-Based) Sharding
Applies a hash function to a key (e.g., `user_id`) to determine the shard.
- **Pros**: Even distribution of data.
- **Cons**: Adding or removing shards (resharding) is very hard.

#### 2. Range-Based Sharding
Splits data based on ranges of a value (e.g., names starting with A-M in Shard 1, N-Z in Shard 2).
- **Pros**: Easy to implement.
- **Cons**: Can lead to unbalanced shards (hotspots).

#### 3. Directory-Based Sharding
A lookup table tracks which shard holds which data.
- **Pros**: Flexible, easy to add shards.
- **Cons**: The lookup table becomes a single point of failure and a bottleneck.

### Comparison

| Strategy | Hotspot Risk | Resharding Difficulty |
| :--- | :--- | :--- |
| **Hash-Based** | Low | High |
| **Range-Based** | High | Low |
| **Directory** | Low | Low |

### Sharding Visual

```mermaid
graph TD
    User -->|Hash(ID) % 3| Router
    Router -->|0| S1[(Shard 1)]
    Router -->|1| S2[(Shard 2)]
    Router -->|2| S3[(Shard 3)]
    style Router fill:#6366f1,color:#fff
```""",
        "difficulty": "Hard",
        "tags": [
          "Sharding",
          "Database Scale",
          "Partitioning"
        ]
    },
    {
        "id": "system-design-24",
        "question": "What is the API Gateway Pattern and why is it used?",
        "answer": """An **API Gateway** is a server that acts as an API front-end, receives API requests, enforces throttling and security policies, passes requests to the back-end service, and then passes the response back to the requester.

### Key Functions
1. **Routing**: Maps external requests to internal microservices.
2. **Aggregation**: Combines data from multiple services into a single response.
3. **Cross-Cutting Concerns**: Handles authentication, authorization, rate limiting, and logging in one place.

### Architecture

```mermaid
graph TD
    Client[Mobile/Web] -->|Request| AG[API Gateway]
    AG -->|Route 1| S1[Auth Service]
    AG -->|Route 2| S2[Product Service]
    AG -->|Route 3| S3[Order Service]
    style AG fill:#f59e0b,color:#fff
```

### Benefits
- **Simplifies Client**: Client only needs to know one endpoint.
- **Decoupling**: Internal services can change without affecting the client.
- **Security**: Centralized point to protect against attacks.

### Drawbacks
- **Single Point of Failure**: If the gateway goes down, everything goes down.
- **Bottleneck**: Can add latency if not scaled properly.""",
        "difficulty": "Medium",
        "tags": [
          "API Gateway",
          "Microservices",
          "Routing"
        ]
    },
    {
        "id": "system-design-25",
        "question": "Explain the Circuit Breaker Pattern in Microservices.",
        "answer": """The **Circuit Breaker Pattern** is used to detect failures and encapsulates the logic of preventing a failure from constantly recurring, during maintenance, temporary external system failure or unexpected system difficulties.

### Why use it?
In a microservice architecture, one service might call another. If the downstream service is slow or down, the calling service might exhaust its resources (threads, memory) waiting for a response, leading to a cascading failure.

### States
1. **Closed**: Normal operation. Requests pass through. If failures exceed a threshold, it trips to *Open*.
2. **Open**: Requests fail immediately without calling the downstream service. This gives the service time to recover. After a timeout, it moves to *Half-Open*.
3. **Half-Open**: Allows a limited number of requests to pass. If they succeed, it closes. If they fail, it opens again.

### State Diagram

```mermaid
stateDiagram-v2
    [*] --> Closed
    Closed --> Open : Failures > Threshold
    Open --> HalfOpen : Timeout
    HalfOpen --> Closed : Success
    HalfOpen --> Open : Failure
```

### Implementation
Libraries like **Resilience4j** (Java) or **Hystrix** (deprecated but conceptual base) provide this functionality.""",
        "difficulty": "Medium",
        "tags": [
          "Circuit Breaker",
          "Fault Tolerance",
          "Resilience"
        ]
    },
    {
        "id": "system-design-26",
        "question": "What are the common Rate Limiting Algorithms?",
        "answer": """**Rate Limiting** controls the rate of traffic sent or received by a network interface or a service.

### Common Algorithms

#### 1. Token Bucket
Tokens are added to a bucket at a fixed rate. Each request consumes a token. If the bucket is empty, the request is rejected.
- **Pros**: Allows bursts of traffic up to the bucket size.
- **Cons**: Hard to tune bucket size and refill rate.

#### 2. Leaky Bucket
Requests enter a bucket and are processed at a fixed rate. If the bucket overflows, requests are discarded.
- **Pros**: Smooths out traffic spikes.
- **Cons**: Bursts can fill the bucket and cause subsequent requests to fail even if the system could handle them later.

#### 3. Fixed Window Counter
Counts requests in fixed time windows (e.g., 1 minute).
- **Pros**: Simple to implement.
- **Cons**: Traffic spike at the edge of the window can allow double the allowed rate (Spike at 0:59 and 1:01).

#### 4. Sliding Window Log / Counter
Tracks the exact timestamp of requests or uses a weighted average of previous windows.
- **Pros**: Most accurate.
- **Cons**: High memory usage for logs.

### Summary Table

| Algorithm | Allows Bursts | Smooths Traffic | Memory Usage |
| :--- | :--- | :--- | :--- |
| **Token Bucket** | Yes | No | Low |
| **Leaky Bucket** | No | Yes | Low |
| **Fixed Window** | No | No | Low |
| **Sliding Window** | No | Yes | High |""",
        "difficulty": "Hard",
        "tags": [
          "Rate Limiting",
          "Algorithms",
          "Traffic Control"
        ]
    },
    {
        "id": "system-design-27",
        "question": "How does Service Discovery work in a Microservices Architecture?",
        "answer": """**Service Discovery** is the automatic detection of devices and services offered by these devices on a computer network.

### Why is it needed?
In a microservices environment, service instances change dynamically due to autoscaling, failures, and updates. Hardcoding IP addresses is impossible.

### Components
1. **Service Registry**: A database containing the network locations of service instances (e.g., Consul, Eureka, ZooKeeper).
2. **Service Provider**: Registers itself with the registry on startup and sends heartbeats.
3. **Service Consumer**: Queries the registry to find the location of a provider.

### Patterns

#### 1. Client-Side Discovery
The client queries the registry, selects an instance (load balancing), and calls it.
- **Pros**: Direct communication, no extra hop.
- **Cons**: Client needs to implement discovery logic.

#### 2. Server-Side Discovery
The client calls a Load Balancer, which queries the registry and routes the request.
- **Pros**: Client is simple.
- **Cons**: Extra network hop through the Load Balancer.

### Workflow

```mermaid
graph LR
    P[Provider] -->|Register| R[Registry]
    C[Client] -->|Query| R
    R -->|IP Address| C
    C -->|Call| P
    style R fill:#10b981,color:#fff
```""",
        "difficulty": "Medium",
        "tags": [
          "Service Discovery",
          "Consul",
          "Microservices"
        ]
    },
    {
        "id": "system-design-28",
        "question": "Explain Leader Election in Distributed Systems.",
        "answer": """**Leader Election** is the process of designating a single node as the organizer or coordinator of some task distributed among several computers (nodes).

### Why is it needed?
To avoid conflicts and ensure consistency, certain tasks (like managing locks or being the source of truth for writes) are best handled by a single leader.

### Common Algorithms

#### 1. Raft / Paxos
Nodes vote to elect a leader. Raft uses a randomized timeout to start elections, ensuring a leader is usually chosen quickly.
- **Used in**: Etcd, Consul.

#### 2. Bully Algorithm
When a node notices the leader is down, it starts an election. The node with the highest ID wins.
- **Pros**: Simple.
- **Cons**: Can lead to many elections if high-ID nodes are unstable.

#### 3. Ring Algorithm
Nodes are organized in a ring. Election messages pass around the ring to find the node with the highest ID.

### Workflow (Raft Example)

```mermaid
graph TD
    F1[Follower] -->|Timeout| C[Candidate]
    C -->|Request Vote| F2[Follower]
    C -->|Request Vote| F3[Follower]
    F2 -->|Vote Yes| C
    F3 -->|Vote Yes| C
    C -->|Becomes| L[Leader]
    style L fill:#10b981,color:#fff
```""",
        "difficulty": "Hard",
        "tags": [
          "Leader Election",
          "Raft",
          "Consensus"
        ]
    },
    {
        "id": "system-design-29",
        "question": "What is the Gossip Protocol and where is it used?",
        "answer": """The **Gossip Protocol** (or epidemic protocol) is a procedure or process of computer-to-computer communication that is based on the way epidemics spread.

### How it Works
1. A node chooses another node at random and shares data.
2. The receiving node combines this data with its own.
3. This process repeats, and the information spreads exponentially through the cluster.

### Characteristics
- **Decentralized**: No single point of failure.
- **Scalable**: Works well with thousands of nodes.
- **Fault Tolerant**: If a node fails, others still spread the info.
- **Eventual Consistency**: It takes time for all nodes to get the update.

### Use Cases
- **Cluster Membership**: Tracking which nodes are alive (e.g., in Cassandra).
- **Failure Detection**: Detecting if a node has stopped responding.
- **Data Replication**: Spreading data updates.

### Visualization

```mermaid
graph TD
    A((Node A)) --> B((Node B))
    A --> C((Node C))
    B --> D((Node D))
    C --> E((Node E))
    style A fill:#6366f1,color:#fff
```
*Information spreads from A to B and C, then from them to others, rapidly covering the network.*""",
        "difficulty": "Hard",
        "tags": [
          "Gossip Protocol",
          "Cassandra",
          "Peer-to-Peer"
        ]
    },
    {
        "id": "system-design-30",
        "question": "What are Vector Databases and why are they important for AI?",
        "answer": """**Vector Databases** are designed to store, index, and search high-dimensional vector embeddings efficiently.

### What is a Vector Embedding?
It is a mathematical representation of data (text, images, audio) as a list of numbers (a vector). Similar data items are mapped to points that are close to each other in the vector space.

### Why not traditional DBs?
Traditional databases query by exact matches or keyword search. They cannot efficiently find "similar" items in high-dimensional space (e.g., finding images similar to a given image).

### Key Features
1. **Similarity Search**: Using distance metrics like Cosine Similarity or Euclidean Distance to find the nearest neighbors.
2. **Approximate Nearest Neighbor (ANN)** algorithms: To search billions of vectors in milliseconds (e.g., HNSW, IVF).

### Use Cases
- **Retrieval-Augmented Generation (RAG)**: Providing relevant context to LLMs.
- **Recommendation Systems**: Finding similar products or content.
- **Semantic Search**: Searching by meaning rather than keywords.

### Popular Vector Databases
- **Pinecone** (Managed).
- **Milvus** (Open Source).
- **Qdrant**.
- **pgvector** (Postgres extension).""",
        "difficulty": "Medium",
        "tags": [
          "Vector Database",
          "AI",
          "Embeddings"
        ]
    }
]

data.extend(new_questions)

with open(filepath, 'w') as f:
    json.dump(data, f, indent=2)

print(f"Appended {len(new_questions)} questions. Total: {len(data)}")
