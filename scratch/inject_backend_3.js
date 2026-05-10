const fs = require('fs');
const data = require('../src/data/roadmap-data.json');
const backend = data[2].interviewVault;

const answers = {
"backend-51": `**GraphQL** provides a declarative way to fetch exactly the data needed, reducing over-fetching and under-fetching.

### GraphQL vs REST
\`\`\`mermaid
graph TD
  subgraph REST
    R[Client] -->|GET /users/1| E1[User Endpoint]
    R -->|GET /users/1/posts| E2[Posts Endpoint]
    R -->|GET /users/1/followers| E3[Followers Endpoint]
    E1 -.->|Extra data| R
  end
  subgraph GraphQL
    G[Client] -->|Single Query| Q[GraphQL Endpoint]
    Q -->|Resolve user| DB[(DB)]
    Q -->|Resolve posts| DB
    Q -->|Resolve followers| DB
    DB -.->|Exact data| G
  end
  style G fill:#e535ab,color:#fff
  style Q fill:#e535ab,color:#fff
\`\`\`

### Key Features
| Feature | Description | Benefit |
|---------|-------------|---------|
| Strong Typing | Schema defines all types | Automatic validation |
| Introspection | API can be queried for schema | Auto-generating docs |
| Single Endpoint | All requests to \`/graphql\` | Simpler routing |
| Subscriptions | Real-time updates via WS | Built-in reactivity |`,

"backend-52": `**N+1 Query Problem** occurs when an application makes N additional database queries to fetch related data for N items.

### The Problem
\`\`\`mermaid
sequenceDiagram
  participant App
  participant DB
  App->>DB: SELECT * FROM users (returns 100 users)
  loop For each user
    App->>DB: SELECT * FROM posts WHERE user_id = X
  end
  Note over App,DB: Total queries: 1 + 100 = 101 queries!
\`\`\`

### Solutions
| Solution | Approach | Example |
|----------|----------|---------|
| Eager Loading | Fetch all needed data upfront | \`JOIN\` or \`IN (id list)\` |
| DataLoader | Batch and cache requests | GraphQL data loading |
| Stored Procs | Execute logic in database | \`CALL get_users_with_posts()\` |
| Denormalization | Store related data together | Document DBs |`,

"backend-53": `**Reverse Proxy** sits in front of web servers to distribute traffic, cache content, and improve security.

### Reverse Proxy Architecture
\`\`\`mermaid
graph LR
  C1[Client 1] --> RP[Reverse Proxy Nginx/HAProxy]
  C2[Client 2] --> RP
  C3[Client 3] --> RP
  RP -->|Load Balance| S1[Web Server 1]
  RP -->|Load Balance| S2[Web Server 2]
  RP -->|Load Balance| S3[Web Server 3]
  RP --> CCH[(Static Cache)]
  style RP fill:#f39c12,color:#fff
\`\`\`

### Benefits
| Benefit | Description |
|---------|-------------|
| Load Balancing | Distributes traffic across backend servers |
| SSL Termination | Handles HTTPS decryption, reducing server load |
| Caching | Serves static content without hitting backend |
| Security | Hides backend IP, blocks malicious requests |
| Compression | Compresses responses (gzip/brotli) |`,

"backend-54": `**gRPC Streaming** allows sending multiple messages over a single RPC call, useful for continuous data.

### Streaming Types
\`\`\`mermaid
graph TD
  subgraph Server Streaming
    C1[Client] -->|1 Request| S1[Server]
    S1 -.->|Stream of Responses| C1
  end
  subgraph Client Streaming
    C2[Client] -.->|Stream of Requests| S2[Server]
    S2 -->|1 Response| C2
  end
  subgraph Bidirectional
    C3[Client] -.->|Stream| S3[Server]
    S3 -.->|Stream| C3
  end
  style C3 fill:#3498db,color:#fff
  style S3 fill:#2ecc71,color:#fff
\`\`\`

### Use Cases
| Type | Use Case |
|------|----------|
| Server | Stock tickers, live score updates |
| Client | Large file uploads, telemetry data |
| Bidirectional | Chat applications, multiplayer games |`,

"backend-55": `**Server-Sent Events (SSE)** provide a unidirectional, real-time stream of data from server to client over HTTP.

### SSE Connection Flow
\`\`\`mermaid
sequenceDiagram
  participant C as Client
  participant S as Server
  C->>S: HTTP GET /events (Accept: text/event-stream)
  S->>C: 200 OK (Connection remains open)
  S->>C: data: {"msg": "Update 1"}\n\n
  S->>C: data: {"msg": "Update 2"}\n\n
  S->>C: data: {"msg": "Update 3"}\n\n
  Note over C,S: Server pushes data until connection closes
\`\`\`

### SSE vs WebSockets
| Feature | SSE | WebSockets |
|---------|-----|------------|
| Direction | Server to Client | Bidirectional |
| Protocol | HTTP | WS/WSS |
| Reconnection | Automatic | Manual implementation |
| Data Format | Text only (UTF-8) | Text and Binary |`,

"backend-56": `**Message Queue vs Pub/Sub** are two distinct messaging patterns with different behaviors.

### Pattern Comparison
\`\`\`mermaid
graph TD
  subgraph Message Queue P2P
    P1[Producer] --> Q[Queue]
    Q -->|Message 1| C1[Consumer A]
    Q -->|Message 2| C2[Consumer B]
    Note over C1,C2: Each message consumed ONCE
  end
  subgraph Pub/Sub
    PUB[Publisher] --> T[Topic]
    T -->|Message 1| S1[Subscriber A]
    T -->|Message 1| S2[Subscriber B]
    Note over S1,S2: Each message consumed by ALL subscribers
  end
  style Q fill:#e74c3c,color:#fff
  style T fill:#9b59b6,color:#fff
\`\`\`

### Characteristics
| Feature | Message Queue | Pub/Sub |
|---------|--------------|---------|
| Consumer Model | Competing consumers | Multiple independent consumers |
| Delivery | Point-to-Point | Broadcast |
| Persistence | Usually high | Varies (often ephemeral) |
| Example | RabbitMQ Work Queues | Kafka, Redis Pub/Sub |`,

"backend-57": `**Dead Letter Queue (DLQ)** holds messages that cannot be processed successfully after multiple attempts.

### DLQ Workflow
\`\`\`mermaid
graph LR
  P[Producer] -->|Publish| Q[Main Queue]
  Q -->|Consume| W[Worker]
  W -.->|Fail 1| Q
  W -.->|Fail 2| Q
  W -.->|Fail 3 (Max)| DLQ[Dead Letter Queue]
  DLQ -->|Alert| OPS[Ops Team]
  OPS -->|Inspect & Fix| REQ[Requeue/Drop]
  style DLQ fill:#e74c3c,color:#fff
  style OPS fill:#f39c12,color:#fff
\`\`\`

### Common Causes for DLQ
| Cause | Description | Solution |
|-------|-------------|----------|
| Poison Pill | Malformed message payload | Fix producer, drop message |
| Dependency Failure | External API down | Fix API, requeue message |
| Logic Error | Bug in consumer code | Deploy fix, requeue message |
| Schema Change | Incompatible message format | Update consumer, requeue |`,

"backend-58": `**Database Connection String** contains all information needed to connect to a database securely.

### Connection String Structure
\`\`\`mermaid
graph TD
  CS[postgres://user:pass@host:5432/dbname?sslmode=require]
  CS --> P[Protocol: postgres]
  CS --> U[Credentials: user:pass]
  CS --> H[Host/Port: host:5432]
  CS --> D[Database: dbname]
  CS --> O[Options: sslmode=require]
  style CS fill:#3498db,color:#fff
\`\`\`

### Security Best Practices
| Practice | Why it matters |
|----------|----------------|
| Use Environment Variables | Prevents hardcoding secrets in source control |
| Enforce SSL/TLS | Encrypts data in transit between app and DB |
| Least Privilege User | Limits damage if credentials are compromised |
| Rotate Passwords | Reduces risk from leaked credentials |`,

"backend-59": `**Zero-Downtime Deployment** strategies allow releasing new versions without interrupting user traffic.

### Blue-Green Deployment
\`\`\`mermaid
graph TD
  LB[Load Balancer] -->|100% Traffic| B[Blue Environment v1.0]
  G[Green Environment v1.1] -.->|Idle/Testing| G
  Note over LB,G: Switch Traffic
  LB -->|100% Traffic| G
  B -.->|Standby/Rollback| B
  style B fill:#3498db,color:#fff
  style G fill:#2ecc71,color:#fff
\`\`\`

### Deployment Strategies
| Strategy | Pros | Cons |
|----------|------|------|
| Blue-Green | Instant rollback, safe testing | Requires 2x infrastructure |
| Canary | Gradual risk exposure | Complex routing/metrics |
| Rolling | Cost-effective | Slow deployment/rollback |
| Shadow | Tests with real traffic safely | Complex to setup, side-effects |`,

"backend-60": `**Stateful vs Stateless** backend architectures affect scalability and reliability.

### Architectural Difference
\`\`\`mermaid
graph TD
  subgraph Stateful Server
    C1[Client] <-->|Session ID| S1[Server 1]
    S1 --- MEM[(Local Memory)]
    Note over C1,S1: Client must always talk to Server 1
  end
  subgraph Stateless Server
    C2[Client] <-->|JWT Token| S2[Server A]
    C2 <-->|JWT Token| S3[Server B]
    S2 --- DB[(Shared DB/Cache)]
    S3 --- DB
    Note over C2,S3: Client can talk to any server
  end
  style MEM fill:#e74c3c,color:#fff
  style DB fill:#2ecc71,color:#fff
\`\`\`

### Comparison
| Feature | Stateful | Stateless |
|---------|----------|-----------|
| Scalability | Hard (requires sticky sessions) | Easy (horizontal scaling) |
| Resilience | Poor (server crash loses state) | Excellent (any server can handle) |
| Complexity | Easier mental model initially | Harder (state must be externalized) |
| Performance | Fast (local memory access) | Slower (network call to DB/Cache) |`,

"backend-61": `**CORS (Cross-Origin Resource Sharing)** is a browser security feature that restricts cross-origin HTTP requests.

### CORS Preflight Flow
\`\`\`mermaid
sequenceDiagram
  participant B as Browser (domain-a.com)
  participant S as API (api-b.com)
  Note over B,S: Client wants to send PUT request
  B->>S: OPTIONS /resource (Origin: domain-a.com)
  S-->>B: 200 OK (Access-Control-Allow-Origin: domain-a.com)
  B->>S: PUT /resource (Actual Request)
  S-->>B: 200 OK
\`\`\`

### Key CORS Headers
| Header | Purpose |
|--------|---------|
| \`Access-Control-Allow-Origin\` | Specifies which origins can access the resource |
| \`Access-Control-Allow-Methods\` | Specifies allowed HTTP methods (GET, POST, etc.) |
| \`Access-Control-Allow-Headers\` | Specifies allowed custom headers |
| \`Access-Control-Allow-Credentials\` | Allows sending cookies/auth headers across origins |`,

"backend-62": `**Rate Limiting vs Throttling**: Both control traffic, but serve different primary purposes.

### Traffic Control Mechanisms
\`\`\`mermaid
graph TD
  REQ[Incoming Requests] --> CHK{Traffic Check}
  CHK -->|Rate Limiting| RL[Block excessive requests<br/>Returns 429]
  CHK -->|Throttling| TH[Slow down requests<br/>Queue/Delay]
  RL --> DROP[Drop Request]
  TH --> Q[Process Slowly]
  style RL fill:#e74c3c,color:#fff
  style TH fill:#f39c12,color:#fff
\`\`\`

### Differences
| Feature | Rate Limiting | Throttling |
|---------|--------------|------------|
| Goal | Protect API from abuse/overload | Smooth out traffic spikes |
| Action | Reject requests (HTTP 429) | Delay or deprioritize requests |
| Client Exp | Sees errors, must implement retry | Sees higher latency |
| Use Case | API quotas, preventing DDoS | Managing background job processing |`,

"backend-63": `**Dependency Injection (DI)** is a design pattern where objects receive their dependencies rather than creating them.

### DI Concept
\`\`\`mermaid
graph TD
  subgraph Tightly Coupled (No DI)
    A1[Service] -->|creates| B1[Database Repo]
    A1 -->|creates| C1[Logger]
  end
  subgraph Dependency Injection
    INJ[DI Container / Injector] -->|provides| B2[Database Repo]
    INJ -->|provides| C2[Logger]
    INJ -->|injects into| A2[Service]
    B2 -.-> A2
    C2 -.-> A2
  end
  style INJ fill:#2ecc71,color:#fff
  style A1 fill:#e74c3c,color:#fff
\`\`\`

### Benefits
| Benefit | Description |
|---------|-------------|
| Testability | Easily mock dependencies for unit testing |
| Loose Coupling | Components don't depend on concrete implementations |
| Reusability | Components can be reused in different contexts |
| Maintainability | Centralized configuration of dependencies |`,

"backend-64": `**Pagination** strategies affect performance when handling large datasets.

### Offset vs Keyset Pagination
\`\`\`mermaid
graph TD
  subgraph Offset/Limit Pagination
    O1[Query: LIMIT 10 OFFSET 100000]
    O1 --> O2[DB scans 100010 rows]
    O2 --> O3[Discards first 100000]
    O3 --> O4[Returns 10 rows]
  end
  subgraph Keyset (Cursor) Pagination
    C1[Query: WHERE id > last_seen_id LIMIT 10]
    C1 --> C2[DB uses Index to find start]
    C2 --> C3[Scans exactly 10 rows]
    C3 --> C4[Returns 10 rows + new cursor]
  end
  style O2 fill:#e74c3c,color:#fff
  style C2 fill:#2ecc71,color:#fff
\`\`\`

### Strategy Comparison
| Strategy | Implementation | Performance at Scale | Drawbacks |
|----------|----------------|----------------------|-----------|
| Offset/Limit | Simple (\`page=5\`) | Poor (scans skipped rows) | Inconsistent if data changes |
| Keyset/Cursor | Moderate (\`after=xyz\`) | Excellent (uses indexes) | Hard to jump to specific pages |
| Page Token | Complex (opaque token) | Excellent | Requires backend state/encoding |`,

"backend-65": `**API First Design** prioritizes API design and contracts before implementation begins.

### API First Workflow
\`\`\`mermaid
graph LR
  REQ[Requirements] --> DES[Design API Contract OpenAPI/Swagger]
  DES --> MOCK[Generate Mock Server]
  MOCK --> FRONT[Frontend Dev Starts]
  MOCK --> BACK[Backend Dev Starts]
  FRONT --> INT[Integration Testing]
  BACK --> INT
  style DES fill:#9b59b6,color:#fff
  style MOCK fill:#3498db,color:#fff
\`\`\`

### Key Benefits
| Benefit | Description |
|---------|-------------|
| Parallel Development | Frontend and backend teams can work simultaneously |
| Better Developer Experience | Clear contracts and expectations |
| Consistent Architecture | APIs are treated as first-class products |
| Automated Tooling | Generate SDKs, docs, and mocks from the spec |`,

"backend-66": `**Two-Phase Commit (2PC)** ensures atomic distributed transactions across multiple databases.

### 2PC Protocol
\`\`\`mermaid
sequenceDiagram
  participant C as Coordinator
  participant D1 as Database 1
  participant D2 as Database 2
  Note over C,D2: Phase 1: Prepare
  C->>D1: Prepare to Commit?
  C->>D2: Prepare to Commit?
  D1-->>C: Yes (Ready)
  D2-->>C: Yes (Ready)
  Note over C,D2: Phase 2: Commit
  C->>D1: Commit!
  C->>D2: Commit!
  D1-->>C: Acknowledged
  D2-->>C: Acknowledged
\`\`\`

### Drawbacks & Alternatives
| Drawback | Description | Alternative Pattern |
|----------|-------------|---------------------|
| Blocking | Resources are locked until resolution | Saga Pattern |
| Single Point of Failure | Coordinator crash can leave DBs in limbo | Event Sourcing |
| Poor Scalability | Overhead increases with more nodes | Eventual Consistency |`,

"backend-67": `**Consensus Algorithms** (Paxos, Raft) ensure a cluster of nodes agrees on data state despite failures.

### Raft Leader Election
\`\`\`mermaid
stateDiagram-v2
  [*] --> Follower: Start
  Follower --> Candidate: Election Timeout
  Candidate --> Leader: Receives majority votes
  Candidate --> Follower: Discovers higher term leader
  Candidate --> Candidate: Election Timeout (Split vote)
  Leader --> Follower: Discovers higher term leader
\`\`\`

### Key Concepts
| Concept | Description |
|---------|-------------|
| Quorum | Majority of nodes needed to make a decision (N/2 + 1) |
| Leader/Follower | Strong leader handles writes, followers replicate |
| Heartbeats | Leader sends periodic signals to maintain authority |
| Split Brain | Network partition causing multiple leaders (prevented by quorum) |`,

"backend-68": `**Database Normalization vs Denormalization** balances write consistency against read performance.

### Normalization Forms
\`\`\`mermaid
graph TD
  UN[Unnormalized Data] -->|Remove repeating groups| 1NF[1st Normal Form]
  1NF -->|Remove partial dependencies| 2NF[2nd Normal Form]
  2NF -->|Remove transitive dependencies| 3NF[3rd Normal Form]
  3NF -.->|Optimize for Reads| DENORM[Denormalization]
  style 3NF fill:#2ecc71,color:#fff
  style DENORM fill:#f39c12,color:#fff
\`\`\`

### Trade-offs
| Aspect | Normalized (3NF) | Denormalized |
|--------|------------------|--------------|
| Redundancy | Minimal | High |
| Write Performance | Fast (update one place) | Slower (update many places) |
| Read Performance | Slower (requires JOINs) | Fast (single row read) |
| Data Integrity | Strong | Requires application logic |`,

"backend-69": `**Consistent Hashing** distributes data across nodes smoothly, minimizing reorganization when nodes are added/removed.

### Consistent Hashing Ring
\`\`\`mermaid
graph TD
  RING((Hash Ring 0-359°))
  N1[Node A: 0°] --> RING
  N2[Node B: 120°] --> RING
  N3[Node C: 240°] --> RING
  K1[Key 1: 45°] -.->|Stores in| N2
  K2[Key 2: 150°] -.->|Stores in| N3
  K3[Key 3: 300°] -.->|Stores in| N1
  style RING fill:none,stroke:#333,stroke-width:2px
  style N1 fill:#3498db,color:#fff
  style N2 fill:#e74c3c,color:#fff
  style N3 fill:#2ecc71,color:#fff
\`\`\`

### Why it's important
| Traditional Hashing (\`key % N\`) | Consistent Hashing |
|---------------------------------|--------------------|
| Adding a node changes \`N\` | Nodes placed on a hash ring |
| ALMOST ALL keys must move | Only a fraction (\`K/N\`) of keys move |
| Massive cache invalidation | Minimal cache disruption |
| Poor scalability | Essential for distributed caches (Memcached, Dynamo) |`,

"backend-70": `**B-Tree vs LSM-Tree** are the two primary data structures used in database storage engines.

### Storage Architectures
\`\`\`mermaid
graph TD
  subgraph B-Tree PostgreSQL/MySQL
    B[Update in place] --> B1[Read page from Disk]
    B1 --> B2[Modify in Memory]
    B2 --> B3[Write page back to Disk]
    Note over B,B3: High Write Amplification
  end
  subgraph LSM-Tree Cassandra/RocksDB
    L[Append only] --> L1[Write to MemTable]
    L1 --> L2[Flush to immutable SSTable on Disk]
    L2 --> L3[Background Compaction merges SSTables]
    Note over L,L3: High Read Amplification
  end
  style B3 fill:#e74c3c,color:#fff
  style L1 fill:#2ecc71,color:#fff
\`\`\`

### Comparison
| Feature | B-Tree | LSM-Tree |
|---------|--------|----------|
| Best For | Read-heavy workloads | Write-heavy workloads |
| Write Speed | Slower (random I/O) | Faster (sequential I/O) |
| Read Speed | Faster | Slower (must check multiple levels) |
| Fragmentation | Can suffer from fragmentation | Handled by compaction |`,

"backend-71": `**Long Polling** is a technique where the server holds a client connection open until new data is available.

### Polling Mechanisms
\`\`\`mermaid
sequenceDiagram
  participant C as Client
  participant S as Server
  Note over C,S: Standard Polling
  C->>S: Got data?
  S-->>C: No
  C->>S: Got data?
  S-->>C: No
  Note over C,S: Long Polling
  C->>S: Got data? (Holds connection)
  Note over S: ...waits for event...
  S-->>C: Yes, here it is!
  C->>S: Got more data? (Reconnects immediately)
\`\`\`

### Evolution of Real-time Web
| Technology | Mechanism | Overhead | Use Case |
|------------|-----------|----------|----------|
| Short Polling | Repeated requests | Very High | Simple, legacy apps |
| Long Polling | Held requests | Medium | Fallback for strict firewalls |
| Server-Sent Events | Unidirectional stream | Low | Live feeds, notifications |
| WebSockets | Bidirectional stream | Lowest | Chat, multiplayer games |`,

"backend-72": `**Backpressure** is a mechanism to handle situations where a fast producer overwhelms a slow consumer.

### Backpressure Strategies
\`\`\`mermaid
graph TD
  P[Fast Producer] --> B{Buffer Full?}
  B -->|Yes| S1[Drop/Sample Data]
  B -->|Yes| S2[Buffer/Queue Data]
  B -->|Yes| S3[Signal Producer to Slow Down]
  B -->|No| C[Slow Consumer]
  style S3 fill:#2ecc71,color:#fff
  style S1 fill:#e74c3c,color:#fff
\`\`\`

### Handling Strategies
| Strategy | Behavior | When to Use |
|----------|----------|-------------|
| Control/Signal | Tell producer to slow down (TCP window) | Best overall, requires bidirectional comms |
| Drop/Shedding | Discard newest or oldest messages | Metrics, video streaming |
| Buffering | Queue messages until memory limit | Temporary spikes, bursty traffic |
| Scaling | Add more consumers dynamically | Long-term sustained high load |`,

"backend-73": `**Blue-Green vs Canary Deployments** offer different ways to mitigate release risk.

### Canary Deployment
\`\`\`mermaid
graph TD
  LB[Load Balancer / Router] -->|90% Traffic| V1[Stable Version 1.0]
  LB -->|10% Traffic| V2[Canary Version 1.1]
  V2 -.->|Monitor Metrics| METRICS[Observability]
  METRICS -->|If Healthy| INCREASE[Increase to 25%, 50%, 100%]
  METRICS -->|If Errors| ROLLBACK[Route 100% back to V1.0]
  style V1 fill:#3498db,color:#fff
  style V2 fill:#f39c12,color:#fff
\`\`\`

### Strategy Choice
| Scenario | Recommended Strategy | Why? |
|----------|----------------------|------|
| Major infrastructure change | Blue-Green | Clean switch, easy instant rollback |
| High-risk algorithm update | Canary | Limits impact of bugs to small user base |
| Database schema change | Parallel/Expand-Contract | Neither works well for breaking DB changes |`,

"backend-74": `**API Authentication Mechanisms** secure endpoints using different token styles.

### Auth Comparison
\`\`\`mermaid
graph TD
  AUTH[Authentication] --> S[Stateful: Sessions]
  AUTH --> SL[Stateless: JWT]
  AUTH --> K[API Keys]
  S -->|Stores session in DB| DB[(Redis/DB)]
  SL -->|Validates signature locally| CPU[CPU Crypto Check]
  K -->|Lookup key permissions| DB
  style S fill:#3498db,color:#fff
  style SL fill:#2ecc71,color:#fff
\`\`\`

### Mechanisms
| Type | Characteristics | Best Use Case |
|------|-----------------|---------------|
| Basic Auth | Base64 encoded creds, insecure without TLS | Legacy systems, simple internal tools |
| Session Cookies | Server stores state, sends Session ID | Traditional web apps |
| JWT (Bearer) | Self-contained, cryptographically signed | Microservices, SPAs, Mobile apps |
| API Keys | Static tokens assigned to developers | B2B APIs, third-party integrations |`,

"backend-75": `**Outbox Pattern** guarantees reliable messaging when saving data to a database and publishing an event.

### The Dual-Write Problem & Solution
\`\`\`mermaid
graph TD
  subgraph Dual-Write Problem
    A1[Service] -->|1. Save| DB1[(Database)]
    A1 -->|2. Publish| MQ1[Message Broker]
    Note over A1,MQ1: What if step 2 fails? Data inconsistency!
  end
  subgraph Outbox Pattern
    A2[Service] -->|1. Transaction: Save entity + Save event| DB2[(DB + Outbox Table)]
    R[Relay / CDC / Debezium] -->|2. Read Outbox| DB2
    R -->|3. Publish reliably| MQ2[Message Broker]
  end
  style DB2 fill:#2ecc71,color:#fff
  style R fill:#f39c12,color:#fff
\`\`\`

### Implementation Approaches
| Approach | Description | Pros/Cons |
|----------|-------------|-----------|
| Polling Publisher | Background worker polls outbox table | Simple to build / High DB load, latency |
| Transaction Log Tailing (CDC) | Tool (like Debezium) reads DB binlog | Real-time, low impact / Complex setup |`
};

backend.forEach(q => { if (answers[q.id]) q.answer = answers[q.id]; });
fs.writeFileSync('./src/data/roadmap-data.json', JSON.stringify(data, null, 2));
console.log('Backend 51-75 injected');
