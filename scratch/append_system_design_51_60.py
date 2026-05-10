import json
import os

filepath = 'c:/projects/roadmap/scratch/system_design_100.json'

with open(filepath, 'r') as f:
    data = json.load(f)

new_questions = [
    {
        "id": "system-design-51",
        "question": "Compare Monolithic vs Microservices Architecture.",
        "answer": """**Monolithic Architecture** builds a software application as a single, indivisible unit. **Microservices Architecture** builds it as a collection of small, independent services.

### Monolith
- **Pros**: Simple to develop, test, and deploy initially. Low latency (in-memory calls).
- **Cons**: Becomes a "big ball of mud" as it grows. Scaling is all-or-nothing. Hard to adopt new technologies.

### Microservices
- **Pros**: Independent deployment, scaling, and technology stack. High fault isolation.
- **Cons**: Complex to manage, network latency, data consistency challenges (distributed transactions).

### Comparison

| Feature | Monolith | Microservices |
| :--- | :--- | :--- |
| **Development** | Simple | Complex |
| **Deployment** | Single unit | Independent |
| **Scaling** | Horizontal (Full app) | Horizontal (Targeted) |
| **Data** | Single DB | DB per service |

### Architecture

```mermaid
graph LR
    subgraph Monolith
    M[App: Auth, Product, Order] --> DB[(Single DB)]
    end
    subgraph Microservices
    A[Auth] --> DB1[(Auth DB)]
    P[Product] --> DB2[(Product DB)]
    O[Order] --> DB3[(Order DB)]
    end
```""",
        "difficulty": "Easy",
        "tags": [
          "Architecture",
          "Microservices",
          "Monolith"
        ]
    },
    {
        "id": "system-design-52",
        "question": "Explain Database Normalization vs Denormalization.",
        "answer": """**Normalization** is the process of organizing data to reduce redundancy. **Denormalization** is the process of adding redundant data to speed up reads.

### Normalization
- **Goal**: Minimize redundancy, prevent anomalies.
- **Pros**: Saves storage, data integrity is easy to maintain.
- **Cons**: Requires complex queries with multiple JOINs, which can be slow.
- **Rules**: 1NF, 2NF, 3NF (Boyce-Codd Normal Form).

### Denormalization
- **Goal**: Maximize read performance.
- **Pros**: Queries are fast because data is in one place.
- **Cons**: Redundant data takes more space, risk of data inconsistency on updates.

### Comparison

| Feature | Normalization | Denormalization |
| :--- | :--- | :--- |
| **Redundancy** | Low | High |
| **Read Speed** | Slower (JOINs) | Faster |
| **Write Speed** | Faster | Slower (Multiple updates) |
| **Use Case** | OLTP (Transactional) | OLAP (Analytics), Caching |""",
        "difficulty": "Medium",
        "tags": [
          "Database Design",
          "Normalization",
          "Denormalization"
        ]
    },
    {
        "id": "system-design-53",
        "question": "When to choose SQL vs NoSQL Databases?",
        "answer": """The choice between SQL and NoSQL depends on the specific requirements of the application.

### SQL (Relational)
- **Data Model**: Structured (Tables with rows and columns).
- **Schema**: Fixed.
- **Scaling**: Vertical (more power to the server). Horizontal possible with sharding but complex.
- **Properties**: ACID (Atomicity, Consistency, Isolation, Durability).
- **Use Case**: Financial systems, complex queries with JOINs, structured data.
- **Examples**: MySQL, PostgreSQL, Oracle.

### NoSQL (Non-Relational)
- **Data Model**: Document, Key-Value, Graph, Wide-Column.
- **Schema**: Dynamic.
- **Scaling**: Horizontal (add more servers).
- **Properties**: BASE (Basically Available, Soft state, Eventual consistency).
- **Use Case**: Real-time big data, flexible schema, high write loads.
- **Examples**: MongoDB, Redis, Cassandra, Neo4j.

### Decision Matrix

| Requirement | Choose |
| :--- | :--- |
| **Complex transactions** | SQL |
| **Rapidly changing schema** | NoSQL |
| **Massive scale** | NoSQL |
| **Strong consistency needed** | SQL |""",
        "difficulty": "Easy",
        "tags": [
          "SQL",
          "NoSQL",
          "Database Choice"
        ]
    },
    {
        "id": "system-design-54",
        "question": "What is a Graph Database and when should you use it?",
        "answer": """A **Graph Database** uses graph structures for semantic queries with nodes, edges, and properties to represent and store data.

### Key Concepts
- **Node**: An entity (e.g., User, Product).
- **Edge**: The relationship between nodes (e.g., "knows", "purchased").
- **Property**: Information about a node or edge.

### Why use it?
Traditional relational databases struggle with deep relationship queries (e.g., "friends of friends of friends"). They require recursive JOINs which are extremely slow. Graph databases can traverse relationships in constant time.

### Use Cases
- **Social Networks**: Finding connections and recommendations.
- **Fraud Detection**: Identifying patterns of suspicious activity.
- **Knowledge Graphs**: Storing complex, interconnected information.

### Visual

```mermaid
graph LR
    User1((Alice)) -->|FRIEND| User2((Bob))
    User1 -->|LIKES| Product1((Book))
    User2 -->|LIKES| Product1
    style User1 fill:#6366f1,color:#fff
    style Product1 fill:#10b981,color:#fff
```""",
        "difficulty": "Medium",
        "tags": [
          "Graph Database",
          "Neo4j",
          "Relationships"
        ]
    },
    {
        "id": "system-design-55",
        "question": "What is a Time Series Database (TSDB)?",
        "answer": """A **Time Series Database (TSDB)** is a software system that is optimized for storing and serving time series data through associated pairs of time and value.

### Key Characteristics
- **Timestamped Data**: Every record has a timestamp.
- **High Ingestion Rate**: Optimized for handling continuous streams of data.
- **Time-Range Queries**: Optimized for querying data over a specific time window.
- **Data Retention**: Often includes automatic deletion of old data or downsampling.

### Use Cases
- **Monitoring**: CPU usage, memory usage over time (Prometheus).
- **IoT**: Sensor readings (temperature, pressure).
- **Financial Data**: Stock prices over time.

### Examples
- **InfluxDB**.
- **Prometheus** (specifically for monitoring).
- **TimescaleDB** (PostgreSQL extension).""",
        "difficulty": "Medium",
        "tags": [
          "TSDB",
          "Time Series",
          "Monitoring"
        ]
    },
    {
        "id": "system-design-56",
        "question": "Explain common Load Balancing Algorithms.",
        "answer": """**Load Balancing** distributes incoming network traffic across a group of backend servers.

### Common Algorithms

#### 1. Round Robin
Requests are distributed sequentially to each server in the list.
- **Pros**: Simple.
- **Cons**: Assumes all servers have the same capacity and load.

#### 2. Least Connections
Routes traffic to the server with the fewest active connections.
- **Pros**: Good when connection lengths vary.

#### 3. IP Hash
The client's IP address is hashed to determine which server receives the request.
- **Pros**: Ensures a user consistently connects to the same server (session persistence).

#### 4. Weighted Round Robin / Least Connections
Assigns weights to servers based on their capacity. A server with double the weight gets double the traffic.

### Summary

| Algorithm | Best For | Session Stickiness |
| :--- | :--- | :--- |
| **Round Robin** | Equal server capacity | No |
| **Least Conn** | Varying request times | No |
| **IP Hash** | State-aware apps | Yes |""",
        "difficulty": "Easy",
        "tags": [
          "Load Balancing",
          "Algorithms",
          "Traffic Management"
        ]
    },
    {
        "id": "system-design-57",
        "question": "Explain the DNS Resolution Process.",
        "answer": """The **Domain Name System (DNS)** translates human-readable domain names (e.g., `google.com`) into IP addresses (e.g., `142.250.190.46`).

### Steps in Resolution
When you type a URL in your browser:

1. **Browser Cache**: Checks if it knows the IP.
2. **OS Cache**: Checks the OS hosts file.
3. **Resolver (ISP)**: If not found, asks the ISP's recursive resolver.
4. **Root Server**: Resolver asks the Root server for the TLD (Top-Level Domain) server.
5. **TLD Server**: Resolver asks the TLD server (e.g., `.com`) for the Authoritative Name Server.
6. **Authoritative Server**: Returns the IP address to the Resolver.
7. **Cache & Return**: Resolver caches the IP and returns it to the browser.

### Visual

```mermaid
graph TD
    B[Browser] -->|1| R[Resolver]
    R -->|2| Root[Root Server]
    R -->|3| TLD[TLD Server]
    R -->|4| Auth[Authoritative Server]
    style R fill:#f59e0b,color:#fff
```""",
        "difficulty": "Medium",
        "tags": [
          "DNS",
          "Networking",
          "Caching"
        ]
    },
    {
        "id": "system-design-58",
        "question": "Compare HTTP vs WebSockets for Real-Time Communication.",
        "answer": """Choosing between HTTP and WebSockets depends on the nature of the application.

### HTTP (Short-lived Connections)
- **Model**: Request-Response.
- **Nature**: Stateless, unidirectional (Client initiates).
- **Overhead**: High (Headers sent with every request).
- **Use Case**: Standard web pages, REST APIs.

### WebSockets (Persistent Connections)
- **Model**: Full-duplex bidirectional communication.
- **Nature**: Stateful, connection established once.
- **Overhead**: Low after initial handshake.
- **Use Case**: Chat apps, live sports scores, real-time gaming.

### Comparison

| Feature | HTTP | WebSockets |
| :--- | :--- | :--- |
| **Connection** | Closed after response | Kept open |
| **Initiator** | Always Client | Either Client or Server |
| **Real-time** | Poor (Polling needed) | Excellent |""",
        "difficulty": "Medium",
        "tags": [
          "HTTP",
          "WebSockets",
          "Real-Time"
        ]
    },
    {
        "id": "system-design-59",
        "question": "Compare Long Polling vs Short Polling.",
        "answer": """Both are techniques used to simulate real-time communication over HTTP.

### 1. Short Polling
The client repeatedly asks the server for new data at a fixed interval (e.g., every 5 seconds).
- **Pros**: Simple to implement.
- **Cons**: High network traffic, many empty responses (waste of resources).

### 2. Long Polling
The client asks for data. If the server has no new data, it holds the request open until data becomes available or a timeout occurs.
- **Pros**: More efficient than short polling, closer to real-time.
- **Cons**: Holds server resources (threads) open.

### Visual

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server
    
    Note over C,S: Short Polling
    C->>S: Any new data?
    S-->>C: No
    C->>S: Any new data?
    S-->>C: Yes: Data
    
    Note over C,S: Long Polling
    C->>S: Any new data?
    Note over S: Waits for data...
    S-->>C: Yes: Data
```""",
        "difficulty": "Medium",
        "tags": [
          "Polling",
          "Real-Time",
          "HTTP"
        ]
    },
    {
        "id": "system-design-60",
        "question": "What are Server-Sent Events (SSE)?",
        "answer": """**Server-Sent Events (SSE)** is a technology where a browser receives automatic updates from a server via an HTTP connection.

### Characteristics
- **Unidirectional**: Server to Client only.
- **Protocol**: Standard HTTP.
- **Reconnection**: Built-in automatic reconnection.
- **Data Format**: Text/event-stream.

### Why use it over WebSockets?
If you only need the server to push data to the client (e.g., live stock tickers, news feeds) and don't need the client to send data back over the same connection, SSE is simpler to implement and works over standard HTTP without firewall issues.

### Comparison

| Feature | SSE | WebSockets |
| :--- | :--- | :--- |
| **Direction** | Server -> Client | Bidirectional |
| **Protocol** | HTTP | WebSocket |
| **Complexity** | Low | High |""",
        "difficulty": "Medium",
        "tags": [
          "SSE",
          "Real-Time",
          "HTTP"
        ]
    }
]

data.extend(new_questions)

with open(filepath, 'w') as f:
    json.dump(data, f, indent=2)

print(f"Appended {len(new_questions)} questions. Total: {len(data)}")
