const fs = require('fs');
const data = require('../src/data/roadmap-data.json');
const backend = data[2].interviewVault;

const answers = {
"backend-76": `**CAP Theorem** states that a distributed data store can only simultaneously provide two out of three guarantees: Consistency, Availability, and Partition Tolerance.

### The CAP Triangle
\`\`\`mermaid
graph TD
  C[Consistency (C)<br/>All nodes see same data] --- CA(CA<br/>Relational DBs<br/>PostgreSQL/MySQL)
  A[Availability (A)<br/>Every request gets a response] --- CA
  
  C --- CP(CP<br/>MongoDB/HBase/Redis)
  P[Partition Tolerance (P)<br/>System works despite network drops] --- CP
  
  A --- AP(AP<br/>Cassandra/DynamoDB)
  P --- AP
  
  style C fill:#3498db,color:#fff
  style A fill:#2ecc71,color:#fff
  style P fill:#e74c3c,color:#fff
\`\`\`

### Practical Implications
Since network partitions (P) are unavoidable in distributed systems, you must choose between C and A during a partition:
*   **CP Systems:** Return an error or timeout if they cannot guarantee up-to-date data.
*   **AP Systems:** Return the most recent available data, even if it might be stale.`,

"backend-77": `**Saga Pattern** manages distributed transactions by breaking them into a sequence of local transactions.

### Saga Architecture (Orchestrated)
\`\`\`mermaid
sequenceDiagram
  participant O as Saga Orchestrator
  participant S1 as Order Service
  participant S2 as Payment Service
  participant S3 as Inventory Service
  
  O->>S1: Create Order (Pending)
  S1-->>O: Order Created
  
  O->>S2: Process Payment
  S2-->>O: Payment Failed!
  
  Note over O,S3: Compensation (Rollback) Phase
  O->>S1: Cancel Order (Compensation)
  S1-->>O: Order Cancelled
\`\`\`

### Implementation Styles
| Style | How it works | Pros/Cons |
|-------|--------------|-----------|
| Choreography | Services publish/listen to events independently | Simple, no central logic / Hard to track overall state |
| Orchestration | Central controller tells services what to do | Easier to monitor and test / Single point of failure |`,

"backend-78": `**Caching Strategies** determine how data is loaded into and evicted from a cache.

### Cache-Aside (Lazy Loading)
\`\`\`mermaid
graph TD
  APP[Application] -->|1. Check Cache| CACHE[(Redis/Memcached)]
  CACHE -->|2a. Cache Hit| APP
  CACHE -.->|2b. Cache Miss| APP
  APP -.->|3. Fetch from DB| DB[(Database)]
  DB -.->|4. Return Data| APP
  APP -.->|5. Write to Cache| CACHE
  style CACHE fill:#2ecc71,color:#fff
  style DB fill:#3498db,color:#fff
\`\`\`

### Common Strategies
| Strategy | Description | Best For |
|----------|-------------|----------|
| Cache-Aside | App checks cache first, fetches from DB on miss, then caches | General purpose, read-heavy |
| Write-Through | App writes to cache and DB simultaneously | Data that must not be lost, fast reads |
| Write-Behind | App writes to cache, cache asynchronously writes to DB | Heavy write loads (absorbs spikes) |
| Read-Through | Cache acts as a proxy, fetching from DB on miss | Simplifying app code |`,

"backend-79": `**WebHooks vs Polling**: Techniques for receiving updates from external services.

### Mechanism Comparison
\`\`\`mermaid
graph TD
  subgraph Polling (Client Pull)
    C1[Client] -->|Are we there yet?| S1[Server]
    S1 -->|No| C1
    C1 -->|Are we there yet?| S1
    S1 -->|No| C1
    C1 -->|Are we there yet?| S1
    S1 -->|YES! Data| C1
  end
  subgraph Webhooks (Server Push)
    S2[Server] -->|Event Happens| C2[Client Webhook Endpoint]
    C2 -->|200 OK Acknowledged| S2
    Note over S2,C2: Client just waits passively
  end
  style C1 fill:#e74c3c,color:#fff
  style S2 fill:#2ecc71,color:#fff
\`\`\`

### Key Differences
| Feature | Polling | Webhooks |
|---------|---------|----------|
| Paradigm | Pull | Push |
| Efficiency | Low (many wasted empty requests) | High (only sends when data exists) |
| Real-time | Near real-time (depends on interval) | Instant real-time |
| Setup | Easy (client just loops) | Harder (client needs public endpoint) |`,

"backend-80": `**JWT (JSON Web Token)** is a compact, URL-safe means of representing claims to be transferred between two parties.

### JWT Structure
\`\`\`mermaid
graph LR
  JWT[eyJhbG... . eyJzdWI... . SflKxW...]
  JWT --> H[Header<br/>Algorithm & Type]
  JWT --> P[Payload<br/>Claims/Data]
  JWT --> S[Signature<br/>Crypto Verification]
  
  H -.->|Base64Url| H2[{"alg":"HS256"}]
  P -.->|Base64Url| P2[{"userId":123}]
  S -.->|HMAC/RSA| S2[Ensures data wasn't modified]
  
  style JWT fill:#f39c12,color:#fff
  style S fill:#e74c3c,color:#fff
\`\`\`

### Important Considerations
*   **Not Encrypted:** The payload is Base64 encoded, meaning anyone can read it. Do not put sensitive data (passwords, SSNs) in a JWT.
*   **Stateless Validation:** The server doesn't need to check a database to verify the token, saving database lookups.
*   **Revocation is Hard:** Because they are stateless, you cannot easily invalidate a JWT before it expires (requires blacklists or short lifespans + refresh tokens).`,

"backend-81": `**OAuth 2.0** is an authorization framework that enables a third-party application to obtain limited access to an HTTP service.

### Authorization Code Flow
\`\`\`mermaid
sequenceDiagram
  participant U as User
  participant C as Client App
  participant AS as Auth Server (Google)
  participant RS as Resource Server (API)
  
  U->>C: Click "Login with Google"
  C->>AS: Redirect user to Auth Server
  U->>AS: Authenticate & Grant Permission
  AS->>C: Redirect back with Auth Code
  C->>AS: Exchange Code + Secret for Access Token
  AS->>C: Returns Access Token
  C->>RS: API Request + Access Token
  RS->>C: Protected Data
\`\`\`

### Common Grant Types
| Grant Type | Used By | Description |
|------------|---------|-------------|
| Authorization Code | Server-side web apps | Most secure, uses a backend to exchange code for token |
| PKCE | Mobile / SPAs | Auth Code flow modified for public clients without secrets |
| Client Credentials | Server-to-Server | Machine-to-machine, no user involved |
| Implicit | (Legacy) SPAs | Returns token directly in URL (deprecated for security) |`,

"backend-82": `**Rate Limiting Algorithms** define how traffic is metered and restricted.

### Token Bucket Algorithm
\`\`\`mermaid
graph TD
  FILL[Refill Tokens<br/>e.g., 10 per sec] -->|Drop if full| BKT[(Bucket<br/>Capacity: 50)]
  REQ[Incoming Request] --> CHK{Tokens > 0?}
  CHK -->|Yes| REMOVE[Remove 1 Token]
  REMOVE --> ALLOW[Allow Request 200]
  CHK -->|No| REJECT[Reject Request 429]
  BKT -.-> CHK
  
  style BKT fill:#3498db,color:#fff
  style ALLOW fill:#2ecc71,color:#fff
  style REJECT fill:#e74c3c,color:#fff
\`\`\`

### Common Algorithms
| Algorithm | How it works | Pros/Cons |
|-----------|--------------|-----------|
| Token Bucket | Bucket fills at constant rate, requests take tokens | Allows bursts / Needs memory for buckets |
| Leaky Bucket | Requests queue, processed at constant rate | Smooths traffic / Bursts are delayed |
| Fixed Window | Reset counter every X minutes | Simple / Spikes at window edges (2x traffic possible) |
| Sliding Window | Track timestamps of recent requests | Very accurate / High memory footprint |`,

"backend-83": `**Sharding** (Horizontal Partitioning) splits a large database into smaller, faster, more easily managed parts called shards.

### Database Sharding
\`\`\`mermaid
graph TD
  APP[Application / Router] -->|Shard Key: UserID| HASH{Hash Function}
  HASH -->|IDs 1-333| S1[(Shard 1<br/>DB Node A)]
  HASH -->|IDs 334-666| S2[(Shard 2<br/>DB Node B)]
  HASH -->|IDs 667-999| S3[(Shard 3<br/>DB Node C)]
  
  style S1 fill:#3498db,color:#fff
  style S2 fill:#2ecc71,color:#fff
  style S3 fill:#9b59b6,color:#fff
\`\`\`

### Sharding Challenges
| Challenge | Description |
|-----------|-------------|
| Resharding | Moving data when a shard gets too big or adding new shards |
| Celebrity Problem | Uneven distribution (hotspots) if shard key isn't uniform |
| Joins | Extremely difficult or impossible to join data across different shards |
| Transactions | Distributed transactions across shards are complex and slow |`,

"backend-84": `**Connection Pooling** maintains a cache of database connections so they can be reused.

### Connection Pool Lifecycle
\`\`\`mermaid
graph TD
  APP[Application Thread] -->|Needs DB| POOL[Connection Pool]
  POOL -->|Idle Conn Exists| USE[Return Existing Conn]
  POOL -->|No Idle, Under Max| NEW[Create New Conn]
  POOL -->|At Max Limit| WAIT[Block & Wait]
  
  USE --> EXEC[Execute Query]
  NEW --> EXEC
  
  EXEC --> RET[Return Conn to Pool]
  RET -.-> POOL
  
  style POOL fill:#f39c12,color:#fff
  style WAIT fill:#e74c3c,color:#fff
\`\`\`

### Why it's Critical
Opening a new TCP connection and authenticating with a database for every request is extremely slow (can take tens or hundreds of milliseconds). A connection pool keeps connections open and hands them out, reducing connection overhead to nearly zero.`,

"backend-85": `**Circuit Breaker Pattern** prevents an application from repeatedly trying to execute an operation that is likely to fail.

### Circuit Breaker States
\`\`\`mermaid
stateDiagram-v2
  [*] --> CLOSED: Normal Operation
  CLOSED --> OPEN: Failure Threshold Reached
  OPEN --> HALF_OPEN: Timeout Expires
  HALF_OPEN --> CLOSED: Test Request Succeeds
  HALF_OPEN --> OPEN: Test Request Fails
  
  note right of CLOSED: Requests flow normally
  note left of OPEN: Fast fail, requests blocked
  note right of HALF_OPEN: Allow limited requests to test
\`\`\`

### Use Case
If Service A depends on Service B, and Service B goes down, Service A might exhaust all its threads waiting for timeouts. A circuit breaker detects the failures, "opens" the circuit to immediately reject new requests (saving threads), and periodically checks if Service B is back up.`,

"backend-86": `**Continuous Integration & Continuous Deployment (CI/CD)** automates the software release process.

### CI/CD Pipeline
\`\`\`mermaid
graph LR
  DEV[Developer] -->|Push Code| VCS[Git Repo]
  subgraph CI
    VCS --> BUILD[Compile/Build]
    BUILD --> TEST[Unit/Integration Tests]
    TEST --> LINT[Linting/SAST]
  end
  subgraph CD
    LINT --> ARTIFACT[Docker Image]
    ARTIFACT --> STG[Deploy to Staging]
    STG --> E2E[E2E Tests]
    E2E -->|Approval| PROD[Deploy to Prod]
  end
  
  style TEST fill:#2ecc71,color:#fff
  style PROD fill:#e74c3c,color:#fff
\`\`\`

### Definitions
*   **Continuous Integration (CI):** Automates building and testing code every time a team member commits changes.
*   **Continuous Delivery (CD):** Ensures code is always in a deployable state. Deployments to production might still require manual approval.
*   **Continuous Deployment (CD):** Every change that passes all stages of the pipeline is released to production automatically.`,

"backend-87": `**Infrastructure as Code (IaC)** is the managing and provisioning of infrastructure through machine-readable definition files.

### IaC Workflow (Terraform Example)
\`\`\`mermaid
graph TD
  CODE[main.tf] -->|terraform plan| PLAN[Execution Plan]
  PLAN -->|Review| USER[DevOps Engineer]
  USER -->|Approve| APPLY[terraform apply]
  APPLY --> API[Cloud Provider API]
  API --> AWS((AWS/GCP/Azure))
  AWS -.->|Updates state| STATE[terraform.tfstate]
  
  style CODE fill:#3498db,color:#fff
  style STATE fill:#f39c12,color:#fff
\`\`\`

### Benefits
| Benefit | Description |
|---------|-------------|
| Version Control | Infrastructure changes are tracked via Git like application code |
| Consistency | Eliminates "configuration drift" and manual clickops errors |
| Speed | Spin up entirely new environments (staging, testing) in minutes |
| Tools | Terraform (Cloud agnostic), CloudFormation (AWS), Pulumi (Code-based) |`,

"backend-88": `**Serverless vs Containers**: Two dominant paradigms for deploying cloud-native applications.

### Abstraction Levels
\`\`\`mermaid
graph TD
  subgraph Traditional / IaaS
    OS1[OS] --> R1[Runtime] --> A1[App]
    Note over OS1: You manage OS patches
  end
  subgraph Containers (CaaS)
    K8S[Kubernetes] --> R2[Docker/Runtime] --> A2[App]
    Note over K8S: You manage scaling & images
  end
  subgraph Serverless (FaaS)
    AWS[AWS Lambda] --> A3[App Code Only]
    Note over AWS: You only manage your code
  end
  
  style A3 fill:#2ecc71,color:#fff
\`\`\`

### When to choose which
| Factor | Containers (Kubernetes) | Serverless (Lambda) |
|--------|-------------------------|---------------------|
| Control | High (custom OS, exact runtimes) | Low (provider defines runtime) |
| Scaling | Fast (seconds/minutes) | Instant (milliseconds) |
| State | Can run stateful workloads | Strictly stateless |
| Cost | Pay for allocated capacity | Pay per request/compute time |`,

"backend-89": `**Zero Trust Architecture** assumes that security threats are present both inside and outside the network.

### Zero Trust Principles
\`\`\`mermaid
graph TD
  USER[User/Device] -->|Auth Request| IAM[Identity Provider]
  IAM -->|MFA + Device Posture| DECISION{Policy Engine}
  DECISION -->|Deny| DROP[Access Denied]
  DECISION -->|Allow (Short lived)| GATE[Identity Aware Proxy]
  GATE --> APP1[App 1]
  GATE -.-x APP2[App 2 (No Access)]
  
  style DECISION fill:#e74c3c,color:#fff
  style GATE fill:#3498db,color:#fff
\`\`\`

### Core Tenets
1.  **Never Trust, Always Verify:** No implicit trust based on network location (e.g., being on the corporate VPN means nothing).
2.  **Least Privilege:** Users and services only have access to the exact resources they need, when they need them.
3.  **Assume Breach:** Segment networks, use end-to-end encryption, and monitor analytics to detect anomalous behavior.`,

"backend-90": `**WebSockets** provide a full-duplex, bidirectional communication channel over a single TCP connection.

### WebSocket Handshake
\`\`\`mermaid
sequenceDiagram
  participant C as Client
  participant S as Server
  
  Note over C,S: Initial HTTP Handshake
  C->>S: GET /chat HTTP/1.1<br/>Upgrade: websocket<br/>Sec-WebSocket-Key: dGhlIHNhbXBsZ...
  S-->>C: HTTP/1.1 101 Switching Protocols<br/>Upgrade: websocket<br/>Sec-WebSocket-Accept: s3pPLMBiTxaQ9k...
  
  Note over C,S: Connection is now TCP WebSocket
  C->>S: [Binary/Text Frame] "Hello Server!"
  S-->>C: [Binary/Text Frame] "Hello Client!"
  S-->>C: [Binary/Text Frame] "Server Push Event"
\`\`\`

### Use Cases vs HTTP
Use WebSockets for high-frequency, low-latency, bidirectional data (Chat, Multiplayer Games, Collaborative Editing, Live Financial Tickers). Use standard HTTP for standard request-response operations.`,

"backend-91": `**GraphQL Resolvers** are functions that populate the data for a single field in your schema.

### Resolver Execution
\`\`\`mermaid
graph TD
  Q[Query: { user(id: 1) { name, posts { title } } }] --> ROOT[Root Resolver: user]
  ROOT -->|Returns User Object| U[User Field Resolvers]
  U --> N[name Resolver]
  U --> P[posts Resolver]
  P -->|Returns Array of Posts| PT[Post Field Resolvers]
  PT --> TITLE1[title Resolver (Post 1)]
  PT --> TITLE2[title Resolver (Post 2)]
  
  style ROOT fill:#9b59b6,color:#fff
  style P fill:#3498db,color:#fff
\`\`\`

### The Chain
GraphQL execution is hierarchical. A parent resolver fetches its data, and that data is passed to the children resolvers. If a child field represents a relationship (like \`posts\` on a \`user\`), its resolver must fetch that related data (often requiring DataLoader to prevent N+1 issues).`,

"backend-92": `**Time Series Databases (TSDB)** are optimized for measuring change over time.

### Relational vs TSDB
\`\`\`mermaid
graph TD
  subgraph Relational DB (Update heavy)
    R1[Row 1: User Profile] -->|UPDATE| R1A[Row 1: Updated Profile]
  end
  subgraph TSDB (Append mostly)
    T1[Metric: CPU, Time: 10:00, Value: 50%]
    T2[Metric: CPU, Time: 10:01, Value: 65%]
    T3[Metric: CPU, Time: 10:02, Value: 90%]
    T1 -.-> T2 -.-> T3
  end
  
  style T1 fill:#2ecc71,color:#fff
  style T2 fill:#2ecc71,color:#fff
  style T3 fill:#2ecc71,color:#fff
\`\`\`

### Characteristics of TSDBs (Prometheus, InfluxDB)
| Feature | Explanation |
|---------|-------------|
| Write Heavy | 90%+ of operations are appends. |
| Time-Centric | Primary index is always time. |
| Downsampling | Automatically aggregates older data (e.g., keeping 1-minute averages for a week, then rolling up to 1-hour averages) to save space. |
| Retention | Built-in rules to drop data older than X days. |`,

"backend-93": `**Data Warehouses vs Data Lakes** represent two different approaches to storing analytical data.

### Analytics Storage Architecture
\`\`\`mermaid
graph TD
  SRC[App DBs / APIs / Logs] -->|ETL (Extract Transform Load)| DW[(Data Warehouse<br/>Snowflake / BigQuery)]
  SRC -->|ELT (Extract Load Transform)| DL[(Data Lake<br/>S3 / Cloud Storage)]
  
  DW -->|Structured SQL| BI[Business Intelligence / Dashboards]
  DL -->|Raw/Unstructured| ML[Data Scientists / Machine Learning]
  DL -->|Processing| DW
  
  style DW fill:#3498db,color:#fff
  style DL fill:#2ecc71,color:#fff
\`\`\`

### Key Differences
| Feature | Data Warehouse | Data Lake |
|---------|----------------|-----------|
| Data Type | Structured (Relational) | Unstructured, Semi-structured, Raw |
| Schema | Schema-on-Write (defined before storage) | Schema-on-Read (applied during query) |
| Storage Cost | Expensive | Cheap (Object storage) |
| Target User | Business Analysts (SQL) | Data Scientists (Python/Spark) |`,

"backend-94": `**ETL (Extract, Transform, Load)** is the traditional process of moving data into a data warehouse.

### ETL Pipeline
\`\`\`mermaid
graph LR
  subgraph E [Extract]
    S1[MySQL DB] --> E_PROC[Extraction Script]
    S2[Stripe API] --> E_PROC
  end
  
  subgraph T [Transform]
    E_PROC --> T_PROC[Clean, Join, Format, Aggregrate]
  end
  
  subgraph L [Load]
    T_PROC --> DW[(Data Warehouse)]
  end
  
  style T_PROC fill:#f39c12,color:#fff
\`\`\`

### ETL vs ELT
Modern cloud data warehouses (Snowflake, BigQuery) are so powerful that the paradigm has shifted to **ELT (Extract, Load, Transform)**. Raw data is extracted and loaded directly into the warehouse, and the transformations are executed using the warehouse's own massive SQL compute power (often using tools like dbt).`,

"backend-95": `**MapReduce** is a programming model for processing massive data sets with a parallel, distributed algorithm.

### MapReduce Flow (Word Count Example)
\`\`\`mermaid
graph TD
  IN[Input: "hello world hello"] --> SPLIT[Split]
  SPLIT -->|chunk 1| M1[Map]
  SPLIT -->|chunk 2| M2[Map]
  
  M1 -->|"hello",1<br/>"world",1| SHUFFLE[Shuffle & Sort]
  M2 -->|"hello",1| SHUFFLE
  
  SHUFFLE -->|"hello",[1,1]| R1[Reduce]
  SHUFFLE -->|"world",[1]| R2[Reduce]
  
  R1 --> OUT1["hello",2]
  R2 --> OUT2["world",1]
  
  style M1 fill:#3498db,color:#fff
  style R1 fill:#e74c3c,color:#fff
\`\`\`

### Phases
1.  **Map:** Distribute the input across nodes. Each node processes its chunk and outputs Key-Value pairs.
2.  **Shuffle/Sort:** Group all Key-Value pairs by their Key.
3.  **Reduce:** Process the grouped lists (e.g., sum them up) to produce the final output.`,

"backend-96": `**Elasticsearch** is a distributed, RESTful search and analytics engine built on Apache Lucene.

### Inverted Index Concept
\`\`\`mermaid
graph TD
  subgraph Documents
    D1[Doc 1: "The quick brown fox"]
    D2[Doc 2: "The fast brown fox"]
  end
  
  subgraph Inverted Index (Elasticsearch)
    W1[the] --> L1(Doc 1, Doc 2)
    W2[quick] --> L2(Doc 1)
    W3[brown] --> L3(Doc 1, Doc 2)
    W4[fox] --> L4(Doc 1, Doc 2)
    W5[fast] --> L5(Doc 2)
  end
  
  D1 -.-> Inverted Index
  D2 -.-> Inverted Index
  
  style Inverted Index fill:#f39c12,color:#fff
\`\`\`

### Why it's fast for search
Standard databases map an ID to a document (find doc 1 -> read text). Elasticsearch maps words to the documents that contain them (find "quick" -> immediately know it's in doc 1). This is called an **Inverted Index** and makes full-text search blazingly fast.`,

"backend-97": `**Asymmetric vs Symmetric Encryption**: Different methods for securing data.

### Encryption Types
\`\`\`mermaid
graph TD
  subgraph Symmetric (AES)
    PT1[Plaintext] -->|Shared Secret Key| ENC1[Ciphertext]
    ENC1 -->|Same Shared Key| PT2[Plaintext]
    Note over PT1,PT2: Fast, but sharing the key safely is hard
  end
  
  subgraph Asymmetric (RSA)
    PT3[Plaintext] -->|Recipient's PUBLIC Key| ENC2[Ciphertext]
    ENC2 -->|Recipient's PRIVATE Key| PT4[Plaintext]
    Note over PT3,PT4: Slower, but solves the key exchange problem
  end
  
  style Symmetric fill:#3498db,color:#fff
  style Asymmetric fill:#9b59b6,color:#fff
\`\`\`

### HTTPS (TLS) Uses Both!
1.  **Asymmetric (Handshake):** The client uses the server's public key (from the SSL certificate) to securely send a random session key.
2.  **Symmetric (Data Transfer):** Both sides now have the session key, and use it for fast symmetric encryption of the actual HTTP data.`,

"backend-98": `**Idempotency Keys** prevent duplicate operations (like charging a credit card twice) due to network retries.

### Idempotency Flow
\`\`\`mermaid
sequenceDiagram
  participant C as Client
  participant S as API Server
  participant DB as DB / Redis
  
  C->>S: POST /charge (Idempotency-Key: xyz123)
  S->>DB: Check key 'xyz123'
  DB-->>S: Not found.
  S->>DB: Save 'xyz123' (Status: Processing)
  Note over S: Process Payment...
  S->>DB: Update 'xyz123' (Status: Done, Resp: 200)
  S-->>C: 200 OK
  
  Note over C,S: Client timeout! Client retries automatically.
  
  C->>S: POST /charge (Idempotency-Key: xyz123)
  S->>DB: Check key 'xyz123'
  DB-->>S: Found! Status: Done, Resp: 200
  S-->>C: 200 OK (Cached response, no second charge)
\`\`\`

### Implementation
Clients generate a unique ID (UUID) for the operation and send it in a header (\`Idempotency-Key\`). The server stores this key alongside the result of the operation.`,

"backend-99": `**Server-Side Rendering (SSR) vs Single Page Applications (SPA)**

### Rendering Architectures
\`\`\`mermaid
graph TD
  subgraph SSR (Next.js / Django)
    B1[Browser] -->|GET /page| S1[Server]
    S1 -->|Fetch Data + Render HTML| S1
    S1 -->|Fully Formed HTML| B1
    Note over B1: Fast First Paint, Good SEO
  end
  
  subgraph SPA (React / Vue)
    B2[Browser] -->|GET /page| S2[CDN/Server]
    S2 -->|Empty HTML + JS Bundle| B2
    B2 -->|JS Executes| B2
    B2 -->|Fetch JSON Data| API[API Server]
    API -->|JSON| B2
    B2 -->|Browser Renders DOM| B2
    Note over B2: Slower First Paint, Smooth Nav
  end
  
  style SSR fill:#2ecc71,color:#fff
  style SPA fill:#3498db,color:#fff
\`\`\`

### Hybrid Approaches
Modern frameworks (Next.js, Nuxt) blur the lines using techniques like Static Site Generation (SSG) or Initial SSR followed by SPA-like hydration on the client.`,

"backend-100": `**gRPC** is a modern, high-performance, open-source universal RPC framework developed by Google.

### gRPC Architecture
\`\`\`mermaid
graph LR
  subgraph Client (C++)
    APP[App Code] --> STUB[gRPC Stub]
    STUB -->|Protobuf| HTTP2[HTTP/2 Transport]
  end
  
  HTTP2 -->|Network| HTTP2_S[HTTP/2 Transport]
  
  subgraph Server (Go)
    HTTP2_S -->|Protobuf| S_STUB[gRPC Server Stub]
    S_STUB --> S_APP[Service Implementation]
  end
  
  style STUB fill:#e74c3c,color:#fff
  style S_STUB fill:#e74c3c,color:#fff
\`\`\`

### Key Advantages over REST
| Feature | gRPC | REST |
|---------|------|------|
| Payload | Protobuf (Binary, compact) | JSON (Text, bulky) |
| Protocol | HTTP/2 (Multiplexing, streaming) | Usually HTTP/1.1 |
| Contract | Strict (\`.proto\` files) | Optional (OpenAPI) |
| Code Gen | Built-in (stubs generated automatically) | Requires 3rd party tools |
| Browser Support | Poor (Requires gRPC-Web proxy) | Universal |`
};

backend.forEach(q => { if (answers[q.id]) q.answer = answers[q.id]; });
fs.writeFileSync('./src/data/roadmap-data.json', JSON.stringify(data, null, 2));
console.log('Backend 76-100 injected');
