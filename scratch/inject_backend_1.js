const fs = require('fs');
const data = require('../src/data/roadmap-data.json');
const backend = data[2].interviewVault;

const answers = {
"backend-1": `**Rust** is becoming the backend standard due to its unique combination of **memory safety without garbage collection**, fearless concurrency, and C++-level performance.

### Why Rust?
| Feature | Rust | Go | Java |
|---------|------|-----|------|
| Memory Safety | Compile-time (ownership) | GC | GC |
| Concurrency | Send/Sync traits | Goroutines | Threads/Virtual |
| Performance | ~C++ | ~2x slower | ~3-5x slower |
| Zero-cost Abstractions | Yes | No | No |

### Ownership Model
\`\`\`mermaid
graph LR
  A[Value Created] --> B{Ownership}
  B --> C[Move Semantics]
  B --> D[Borrow &T]
  B --> E[Mutable Borrow &mut T]
  C --> F[Original Invalid]
  D --> G[Multiple Readers OK]
  E --> H[Single Writer Only]
  F --> I[Compile Error if Used]
  G --> J[No Data Race]
  H --> J
\`\`\``,

"backend-2": `**Event-Driven Architecture (EDA)** decouples services through asynchronous event propagation, enabling scalability and resilience.

### Core Patterns
| Pattern | Use Case | Example |
|---------|----------|---------|
| Event Notification | State change alerts | Order placed |
| Event-Carried State | Full data in event | User profile updated |
| Event Sourcing | Audit trail | Banking transactions |
| CQRS | Read/write separation | E-commerce catalog |

### Event Flow
\`\`\`mermaid
graph TD
  P[Producer Service] -->|Publish Event| B[Message Broker]
  B -->|Topic: orders| C1[Inventory Service]
  B -->|Topic: orders| C2[Payment Service]
  B -->|Topic: orders| C3[Notification Service]
  C1 -->|Publish| B2[Stock Updated Event]
  C2 -->|Publish| B3[Payment Processed Event]
  B2 --> DLQ[Dead Letter Queue]
  B3 --> DLQ
  style B fill:#e74c3c,color:#fff
  style DLQ fill:#f39c12,color:#fff
\`\`\``,

"backend-3": `**gRPC** uses HTTP/2 and Protocol Buffers for high-performance RPC, while **REST** uses HTTP/1.1 with JSON.

### Comparison
| Feature | gRPC | REST |
|---------|------|------|
| Protocol | HTTP/2 | HTTP/1.1 |
| Format | Protobuf (binary) | JSON (text) |
| Streaming | Bidirectional | SSE only |
| Code Gen | Built-in | OpenAPI optional |
| Browser | Needs proxy | Native |
| Latency | ~10x faster | Baseline |

### Communication Patterns
\`\`\`mermaid
graph LR
  subgraph gRPC
    A[Client Stub] -->|Binary Protobuf| B[Server Stub]
    B -->|Stream| A
  end
  subgraph REST
    C[HTTP Client] -->|JSON over HTTP/1.1| D[HTTP Server]
    D -->|JSON Response| C
  end
  style A fill:#2ecc71,color:#fff
  style B fill:#2ecc71,color:#fff
  style C fill:#3498db,color:#fff
  style D fill:#3498db,color:#fff
\`\`\``,

"backend-4": `**Zero-Trust Architecture** assumes no implicit trust—every request must be verified regardless of network location.

### Principles
1. **Never trust, always verify** — Authenticate every request
2. **Least privilege** — Minimum permissions needed
3. **Assume breach** — Design for compromise containment

### Zero-Trust Flow
\`\`\`mermaid
graph TD
  U[User/Service] --> A[Identity Provider]
  A -->|JWT Token| G[API Gateway]
  G --> P[Policy Engine]
  P -->|Check| R[Role + Context + Device]
  R -->|Allow| S[Backend Service]
  R -->|Deny| D[403 Forbidden]
  S --> M[Mutual TLS]
  M --> S2[Downstream Service]
  style P fill:#e74c3c,color:#fff
  style M fill:#f39c12,color:#fff
\`\`\``,

"backend-5": `**Database sharding** partitions data across multiple database instances for horizontal scalability.

### Sharding Strategies
| Strategy | Pros | Cons |
|----------|------|------|
| Hash-based | Even distribution | Hard to range query |
| Range-based | Easy range queries | Hot spots |
| Directory-based | Flexible | Lookup overhead |
| Geo-based | Low latency | Uneven load |

### Sharding Architecture
\`\`\`mermaid
graph TD
  App[Application] --> R[Shard Router]
  R -->|user_id % 4 = 0| S1[Shard 0: Users A-F]
  R -->|user_id % 4 = 1| S2[Shard 1: Users G-M]
  R -->|user_id % 4 = 2| S3[Shard 2: Users N-S]
  R -->|user_id % 4 = 3| S4[Shard 3: Users T-Z]
  S1 --> R1[Replica]
  S2 --> R2[Replica]
  style R fill:#9b59b6,color:#fff
\`\`\``,

"backend-6": `**CQRS** (Command Query Responsibility Segregation) separates read and write models for independent scaling.

### CQRS Architecture
\`\`\`mermaid
graph TD
  C[Client] -->|Write| CMD[Command Handler]
  C -->|Read| Q[Query Handler]
  CMD --> WDB[(Write DB - Normalized)]
  CMD -->|Domain Event| EB[Event Bus]
  EB --> PROJ[Projection Builder]
  PROJ --> RDB[(Read DB - Denormalized)]
  Q --> RDB
  style CMD fill:#e74c3c,color:#fff
  style Q fill:#2ecc71,color:#fff
  style EB fill:#f39c12,color:#fff
\`\`\`

### When to Use
| Scenario | Use CQRS? |
|----------|-----------|
| Read-heavy workloads | ✅ Yes |
| Simple CRUD app | ❌ No |
| Complex domain logic | ✅ Yes |
| Event sourcing needed | ✅ Yes |`,

"backend-7": `**Event Sourcing** stores state as a sequence of immutable events rather than current state snapshots.

### Event Store Flow
\`\`\`mermaid
graph LR
  CMD[Command] --> AH[Aggregate Handler]
  AH -->|Validate| ES[(Event Store)]
  ES -->|Event 1: Created| P[Projection]
  ES -->|Event 2: Updated| P
  ES -->|Event 3: Shipped| P
  P --> RV[Read View/Materialized]
  ES -->|Replay All| RB[Rebuild State]
  style ES fill:#e74c3c,color:#fff
  style P fill:#2ecc71,color:#fff
\`\`\`

### Benefits vs Drawbacks
| Benefit | Drawback |
|---------|----------|
| Complete audit trail | Storage growth |
| Temporal queries | Eventual consistency |
| Easy debugging | Complex queries |
| Event replay | Schema evolution |`,

"backend-8": `**Circuit Breaker** prevents cascading failures by stopping calls to a failing service.

### State Machine
\`\`\`mermaid
stateDiagram-v2
  [*] --> Closed
  Closed --> Open: Failure threshold reached
  Open --> HalfOpen: Timeout expires
  HalfOpen --> Closed: Success
  HalfOpen --> Open: Failure
  Closed --> Closed: Success / Below threshold
\`\`\`

### Configuration
| Parameter | Typical Value | Purpose |
|-----------|--------------|---------|
| Failure Threshold | 5 failures | Opens circuit |
| Timeout | 30 seconds | Time before half-open |
| Success Threshold | 3 successes | Closes from half-open |
| Window Size | 60 seconds | Rolling failure window |`,

"backend-9": `**Saga Pattern** manages distributed transactions across microservices without 2PC.

### Orchestration vs Choreography
\`\`\`mermaid
graph TD
  subgraph Orchestration
    O[Saga Orchestrator] -->|1. Create Order| A[Order Service]
    O -->|2. Reserve Stock| B[Inventory Service]
    O -->|3. Charge Payment| C[Payment Service]
    C -->|Fail| O
    O -->|4. Compensate: Release Stock| B
  end
  style O fill:#9b59b6,color:#fff
\`\`\`

### Comparison
| Aspect | Orchestration | Choreography |
|--------|--------------|--------------|
| Coordination | Central orchestrator | Event-driven |
| Complexity | Centralized | Distributed |
| Coupling | Higher to orchestrator | Lower |
| Debugging | Easier | Harder |`,

"backend-10": `**Kubernetes** orchestrates containerized backends with self-healing, scaling, and service discovery.

### K8s Architecture
\`\`\`mermaid
graph TD
  U[User] --> ING[Ingress Controller]
  ING --> SVC[K8s Service]
  SVC --> P1[Pod 1]
  SVC --> P2[Pod 2]
  SVC --> P3[Pod 3]
  P1 --> VOL[(Persistent Volume)]
  HPA[HPA Autoscaler] -->|Scale| DEP[Deployment]
  DEP --> P1
  DEP --> P2
  DEP --> P3
  CM[ConfigMap] --> P1
  SEC[Secret] --> P1
  style SVC fill:#326ce5,color:#fff
  style HPA fill:#f39c12,color:#fff
\`\`\`

### Key Resources
| Resource | Purpose |
|----------|---------|
| Pod | Smallest deployable unit |
| Deployment | Declarative pod management |
| Service | Stable networking endpoint |
| Ingress | External HTTP routing |
| HPA | Auto-scaling |`,

"backend-11": `**GraphQL Federation** composes multiple GraphQL services into a single unified graph.

### Federation Architecture
\`\`\`mermaid
graph TD
  C[Client] --> GW[Apollo Gateway/Router]
  GW -->|Query Plan| US[Users Subgraph]
  GW -->|Query Plan| PS[Products Subgraph]
  GW -->|Query Plan| OS[Orders Subgraph]
  US -->|@key: id| REF[Entity References]
  PS -->|@key: id| REF
  OS -->|extends User| US
  style GW fill:#e535ab,color:#fff
\`\`\`

### Key Directives
| Directive | Purpose |
|-----------|---------|
| @key | Defines entity identity |
| @external | Field from another subgraph |
| @requires | Local fields needed |
| @provides | Fields this subgraph can resolve |`,

"backend-12": `**WebSocket** provides full-duplex communication over a single TCP connection for real-time apps.

### Connection Lifecycle
\`\`\`mermaid
sequenceDiagram
  participant C as Client
  participant S as Server
  C->>S: HTTP Upgrade Request
  S->>C: 101 Switching Protocols
  Note over C,S: WebSocket Connection Open
  C->>S: Send Message (Frame)
  S->>C: Push Message (Frame)
  S->>C: Push Message (Frame)
  C->>S: Ping
  S->>C: Pong
  C->>S: Close Frame
  S->>C: Close Acknowledgement
\`\`\`

### vs Alternatives
| Feature | WebSocket | SSE | Long Polling |
|---------|-----------|-----|-------------|
| Direction | Bidirectional | Server→Client | Client→Server |
| Protocol | ws:// | HTTP | HTTP |
| Overhead | Low | Low | High |
| Reconnect | Manual | Automatic | Built-in |`,

"backend-13": `**OAuth 2.0 + OIDC** is the industry standard for delegated authorization and authentication.

### OAuth 2.0 Authorization Code Flow
\`\`\`mermaid
sequenceDiagram
  participant U as User
  participant A as App
  participant AS as Auth Server
  participant R as Resource Server
  U->>A: Click Login
  A->>AS: Redirect to /authorize
  AS->>U: Show Login Page
  U->>AS: Enter Credentials
  AS->>A: Authorization Code
  A->>AS: Exchange Code + Secret
  AS->>A: Access Token + Refresh Token
  A->>R: API Call + Bearer Token
  R->>A: Protected Resource
\`\`\`

### Grant Types
| Grant | Use Case |
|-------|----------|
| Authorization Code + PKCE | SPAs, Mobile |
| Client Credentials | Machine-to-Machine |
| Device Code | IoT, Smart TV |
| Refresh Token | Token renewal |`,

"backend-14": `**Distributed caching** with **Redis** accelerates reads and reduces database load.

### Caching Strategies
\`\`\`mermaid
graph TD
  A[Application] -->|1. Check Cache| C[(Redis Cache)]
  C -->|Hit| A
  C -->|Miss| DB[(Database)]
  DB -->|2. Fetch| A
  A -->|3. Populate Cache| C
  subgraph Patterns
    WB[Write-Behind]
    WT[Write-Through]
    CA[Cache-Aside]
  end
  style C fill:#d32f2f,color:#fff
  style DB fill:#1976d2,color:#fff
\`\`\`

### Strategy Comparison
| Strategy | Write Path | Consistency | Use Case |
|----------|-----------|-------------|----------|
| Cache-Aside | App manages | Eventual | General |
| Write-Through | Cache then DB | Strong | Financial |
| Write-Behind | Cache, async DB | Eventual | High write |
| Read-Through | Cache fetches | Eventual | Read heavy |`,

"backend-15": `**Message Queues** (RabbitMQ, Kafka, SQS) enable async communication between services.

### Broker Comparison
| Feature | Kafka | RabbitMQ | SQS |
|---------|-------|----------|-----|
| Model | Log-based | Queue | Queue |
| Ordering | Per partition | Per queue | Best effort |
| Throughput | Millions/sec | Thousands/sec | Thousands/sec |
| Replay | Yes | No | No |
| Protocol | Custom | AMQP | HTTP |

### Message Flow
\`\`\`mermaid
graph LR
  P1[Producer 1] -->|Publish| T[Topic/Exchange]
  P2[Producer 2] -->|Publish| T
  T -->|Partition 0| C1[Consumer Group A]
  T -->|Partition 1| C2[Consumer Group A]
  T -->|Partition 0| C3[Consumer Group B]
  T --> DLQ[Dead Letter Queue]
  style T fill:#e74c3c,color:#fff
  style DLQ fill:#f39c12,color:#fff
\`\`\``,

"backend-16": `**API Gateway** provides a single entry point for all client requests, handling cross-cutting concerns.

### Gateway Architecture
\`\`\`mermaid
graph TD
  C[Clients] --> AG[API Gateway]
  AG --> RL[Rate Limiter]
  AG --> AUTH[Authentication]
  AG --> LOG[Logging/Metrics]
  AG --> CB[Circuit Breaker]
  AG -->|/users| US[User Service]
  AG -->|/orders| OS[Order Service]
  AG -->|/products| PS[Product Service]
  style AG fill:#9b59b6,color:#fff
  style RL fill:#e74c3c,color:#fff
\`\`\`

### Features
| Feature | Purpose |
|---------|---------|
| Rate Limiting | Prevent abuse |
| Auth/AuthZ | Centralized security |
| Load Balancing | Distribute traffic |
| Request Transform | Protocol translation |
| Caching | Reduce backend load |`,

"backend-17": `**Microservices communication** patterns determine how services interact at scale.

### Patterns Overview
\`\`\`mermaid
graph TD
  subgraph Synchronous
    A1[Service A] -->|REST/gRPC| B1[Service B]
  end
  subgraph Asynchronous
    A2[Service A] -->|Event| MQ[Message Queue]
    MQ --> B2[Service B]
    MQ --> C2[Service C]
  end
  subgraph Hybrid
    A3[Service A] -->|Command| SAGA[Saga Orchestrator]
    SAGA --> B3[Service B]
    SAGA --> C3[Service C]
  end
  style MQ fill:#e74c3c,color:#fff
  style SAGA fill:#9b59b6,color:#fff
\`\`\`

### Comparison
| Pattern | Latency | Coupling | Reliability |
|---------|---------|----------|-------------|
| Sync REST | Low | High | Lower |
| Async Events | Higher | Low | Higher |
| Saga | Medium | Medium | High |`,

"backend-18": `**Database indexing** strategies dramatically impact query performance.

### Index Types
\`\`\`mermaid
graph TD
  Q[Query] --> QP[Query Planner]
  QP -->|Lookup| BT[B-Tree Index]
  QP -->|Range| BT
  QP -->|Full-text| GIN[GIN/GiST Index]
  QP -->|Geo| SP[Spatial Index]
  QP -->|No Index| FS[Full Table Scan]
  BT --> D[(Data Pages)]
  GIN --> D
  style FS fill:#e74c3c,color:#fff
  style BT fill:#2ecc71,color:#fff
\`\`\`

### Index Comparison
| Index Type | Best For | Write Cost |
|-----------|----------|-----------|
| B-Tree | Equality, Range | Medium |
| Hash | Equality only | Low |
| GIN | Arrays, JSONB, Full-text | High |
| BRIN | Large sequential data | Very Low |
| Partial | Subset of rows | Low |`,

"backend-19": `**Observability** (Logs + Metrics + Traces) gives deep insight into distributed systems.

### Three Pillars
\`\`\`mermaid
graph TD
  APP[Application] --> L[Logs - What happened]
  APP --> M[Metrics - How much]
  APP --> T[Traces - Where/How long]
  L --> ELK[ELK Stack / Loki]
  M --> PROM[Prometheus / Datadog]
  T --> JAE[Jaeger / Tempo]
  ELK --> DASH[Grafana Dashboard]
  PROM --> DASH
  JAE --> DASH
  DASH --> ALERT[Alerting]
  style L fill:#3498db,color:#fff
  style M fill:#2ecc71,color:#fff
  style T fill:#e74c3c,color:#fff
\`\`\`

### Signal Comparison
| Signal | Cardinality | Storage | Use Case |
|--------|------------|---------|----------|
| Logs | High | Expensive | Debugging |
| Metrics | Low | Cheap | Dashboards |
| Traces | Medium | Medium | Latency analysis |`,

"backend-20": `**Connection Pooling** reuses database connections to avoid costly TCP/TLS handshakes.

### Pool Lifecycle
\`\`\`mermaid
stateDiagram-v2
  [*] --> Idle: Connection created
  Idle --> InUse: Checkout
  InUse --> Idle: Return to pool
  InUse --> Closed: Error/Timeout
  Idle --> Closed: Max idle time
  Idle --> HealthCheck: Periodic validation
  HealthCheck --> Idle: Healthy
  HealthCheck --> Closed: Unhealthy
  Closed --> [*]
\`\`\`

### Configuration Guide
| Parameter | Small App | High Traffic |
|-----------|----------|-------------|
| Min Pool | 2 | 10 |
| Max Pool | 10 | 50 |
| Idle Timeout | 300s | 60s |
| Max Lifetime | 1800s | 600s |`,

"backend-21": `**Rate Limiting** algorithms control request throughput to protect services.

### Algorithm Comparison
\`\`\`mermaid
graph LR
  subgraph Token Bucket
    TB[Bucket] -->|Refill rate| TK[Tokens]
    TK -->|Consume| REQ1[Request]
  end
  subgraph Sliding Window
    SW[Window 60s] --> C1[Count: 45/100]
    C1 -->|Slide| C2[Count: 52/100]
  end
  subgraph Leaky Bucket
    LB[Queue] -->|Fixed rate| OUT[Output]
  end
  style TB fill:#2ecc71,color:#fff
  style SW fill:#3498db,color:#fff
  style LB fill:#9b59b6,color:#fff
\`\`\`

### Algorithms
| Algorithm | Burst | Memory | Accuracy |
|-----------|-------|--------|----------|
| Token Bucket | Allows | Low | Good |
| Leaky Bucket | Smooths | Low | Good |
| Fixed Window | Edge burst | Low | Poor |
| Sliding Window | No burst | Higher | Best |`,

"backend-22": `**CAP Theorem** states a distributed system can only guarantee two of three: Consistency, Availability, Partition tolerance.

### CAP Trade-offs
\`\`\`mermaid
graph TD
  CAP[CAP Theorem] --> CP[CP Systems]
  CAP --> AP[AP Systems]
  CAP --> CA[CA Systems - Not Distributed]
  CP --> M[MongoDB, HBase, Redis]
  AP --> C[Cassandra, DynamoDB, CouchDB]
  CA --> PG[PostgreSQL Single Node]
  style CP fill:#e74c3c,color:#fff
  style AP fill:#2ecc71,color:#fff
  style CA fill:#95a5a6,color:#fff
\`\`\`

### Database Choices
| Need | Choose | Example DB |
|------|--------|-----------|
| Strong consistency | CP | PostgreSQL, MongoDB |
| High availability | AP | Cassandra, DynamoDB |
| Financial data | CP | CockroachDB |
| Social media | AP | Cassandra |`,

"backend-23": `**CI/CD pipelines** automate the build, test, and deployment process.

### Pipeline Architecture
\`\`\`mermaid
graph LR
  GIT[Git Push] --> BUILD[Build Stage]
  BUILD --> TEST[Test Stage]
  TEST --> SCAN[Security Scan]
  SCAN --> STG[Deploy Staging]
  STG --> APPROVE[Manual Approval]
  APPROVE --> PROD[Deploy Production]
  PROD --> MON[Monitor/Rollback]
  TEST -->|Fail| NOTIFY[Notify Team]
  style GIT fill:#f39c12,color:#fff
  style PROD fill:#e74c3c,color:#fff
  style MON fill:#2ecc71,color:#fff
\`\`\`

### Deployment Strategies
| Strategy | Downtime | Risk | Rollback |
|----------|----------|------|----------|
| Blue-Green | Zero | Low | Instant |
| Canary | Zero | Very Low | Fast |
| Rolling | Zero | Medium | Slow |
| Recreate | Yes | High | Slow |`,

"backend-24": `**Database migrations** manage schema changes safely in production.

### Migration Workflow
\`\`\`mermaid
graph TD
  DEV[Developer] -->|Write Migration| M[Migration File]
  M --> REV[Code Review]
  REV --> CI[CI Pipeline]
  CI -->|Run on Staging| STG[(Staging DB)]
  STG -->|Validate| PROD[Production Deploy]
  PROD -->|Forward| PDB[(Production DB)]
  PDB -->|If Error| ROLL[Rollback Migration]
  style M fill:#3498db,color:#fff
  style ROLL fill:#e74c3c,color:#fff
\`\`\`

### Best Practices
| Rule | Reason |
|------|--------|
| Forward-only migrations | Predictable state |
| Small, incremental changes | Easier rollback |
| Backward compatible | Zero-downtime deploys |
| Test on prod-like data | Catch performance issues |`,

"backend-25": `**Load Balancing** distributes traffic across servers for reliability and performance.

### Algorithms
\`\`\`mermaid
graph TD
  LB[Load Balancer] -->|Round Robin| S1[Server 1]
  LB -->|Least Connections| S2[Server 2]
  LB -->|IP Hash| S3[Server 3]
  LB -->|Weighted| S4[Server 4 - 2x capacity]
  HC[Health Checker] -->|Probe| S1
  HC -->|Probe| S2
  HC -->|Probe| S3
  HC -->|Remove unhealthy| S4
  style LB fill:#9b59b6,color:#fff
  style HC fill:#2ecc71,color:#fff
\`\`\`

### Layer Comparison
| Layer | Protocol | Speed | Features |
|-------|----------|-------|----------|
| L4 (TCP) | TCP/UDP | Fastest | Basic routing |
| L7 (HTTP) | HTTP | Fast | Content-based routing |
| DNS | DNS | Varies | Geographic routing |`
};

// Apply answers
backend.forEach(q => {
  if (answers[q.id]) {
    q.answer = answers[q.id];
  }
});

fs.writeFileSync('./src/data/roadmap-data.json', JSON.stringify(data, null, 2));
console.log('Backend 1-25 injected successfully');
