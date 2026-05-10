const fs = require('fs');
const data = require('../src/data/roadmap-data.json');
const backend = data[2].interviewVault;

const answers = {
"backend-26": `**Service Mesh** (Istio/Linkerd) handles service-to-service communication with mTLS, observability, and traffic control.

### Service Mesh Architecture
\`\`\`mermaid
graph TD
  subgraph Data Plane
    SA[Service A] --> PA[Sidecar Proxy]
    PA -->|mTLS| PB[Sidecar Proxy]
    PB --> SB[Service B]
  end
  subgraph Control Plane
    CP[Istiod/Control Plane] -->|Config| PA
    CP -->|Config| PB
    CP --> CERT[Cert Authority]
    CP --> DISC[Service Discovery]
  end
  style PA fill:#466bb0,color:#fff
  style PB fill:#466bb0,color:#fff
  style CP fill:#e74c3c,color:#fff
\`\`\`

### Features
| Feature | Without Mesh | With Mesh |
|---------|-------------|-----------|
| mTLS | Manual | Automatic |
| Retries | App code | Config |
| Observability | Instrumentation | Built-in |
| Traffic Split | Load balancer | Fine-grained |`,

"backend-27": `**Idempotency** ensures repeated requests produce the same result—critical for payment and order systems.

### Idempotency Key Flow
\`\`\`mermaid
sequenceDiagram
  participant C as Client
  participant S as Server
  participant DB as Database
  C->>S: POST /payment (Idempotency-Key: abc123)
  S->>DB: Check key abc123
  DB-->>S: Not found
  S->>DB: Process payment + Store result
  S->>C: 200 OK (Payment processed)
  Note over C,S: Network timeout - Client retries
  C->>S: POST /payment (Idempotency-Key: abc123)
  S->>DB: Check key abc123
  DB-->>S: Found - return cached result
  S->>C: 200 OK (Same result, no duplicate)
\`\`\`

### HTTP Method Idempotency
| Method | Idempotent | Safe |
|--------|-----------|------|
| GET | Yes | Yes |
| PUT | Yes | No |
| DELETE | Yes | No |
| POST | No | No |
| PATCH | No | No |`,

"backend-28": `**Distributed Tracing** tracks requests across microservices to identify bottlenecks.

### Trace Propagation
\`\`\`mermaid
graph LR
  A[API Gateway] -->|TraceID: abc| B[Auth Service]
  A -->|TraceID: abc| C[Order Service]
  C -->|TraceID: abc| D[Payment Service]
  C -->|TraceID: abc| E[Inventory Service]
  D -->|TraceID: abc| F[Fraud Check]
  style A fill:#3498db,color:#fff
  style D fill:#e74c3c,color:#fff
\`\`\`

### Components
| Component | Tool | Purpose |
|-----------|------|---------|
| Collector | Jaeger, Zipkin | Gather spans |
| Propagator | OpenTelemetry | Context forwarding |
| Storage | Tempo, Elasticsearch | Span storage |
| Visualizer | Grafana, Jaeger UI | Trace analysis |`,

"backend-29": `**Database replication** ensures data redundancy and read scalability.

### Replication Topologies
\`\`\`mermaid
graph TD
  subgraph Leader-Follower
    L1[Leader] -->|Sync/Async| F1[Follower 1]
    L1 --> F2[Follower 2]
    L1 --> F3[Follower 3]
  end
  subgraph Multi-Leader
    ML1[Leader DC1] <-->|Conflict Resolution| ML2[Leader DC2]
  end
  subgraph Leaderless
    N1[Node 1] <--> N2[Node 2]
    N2 <--> N3[Node 3]
    N1 <--> N3
  end
  style L1 fill:#e74c3c,color:#fff
  style ML1 fill:#9b59b6,color:#fff
  style ML2 fill:#9b59b6,color:#fff
\`\`\`

### Comparison
| Topology | Consistency | Write Throughput | Complexity |
|----------|------------|-----------------|------------|
| Leader-Follower | Strong | Single leader | Low |
| Multi-Leader | Eventual | Multiple | High |
| Leaderless | Tunable | Any node | Medium |`,

"backend-30": `**Containerization with Docker** packages applications with all dependencies for consistent deployments.

### Docker Architecture
\`\`\`mermaid
graph TD
  DF[Dockerfile] -->|Build| IMG[Docker Image]
  IMG -->|Run| C1[Container 1]
  IMG -->|Run| C2[Container 2]
  IMG -->|Push| REG[(Docker Registry)]
  REG -->|Pull| K8S[Kubernetes Cluster]
  C1 --> NET[Docker Network]
  C2 --> NET
  C1 --> VOL[(Volume Mount)]
  style IMG fill:#2496ed,color:#fff
  style REG fill:#f39c12,color:#fff
\`\`\`

### Image Best Practices
| Practice | Impact |
|----------|--------|
| Multi-stage builds | Smaller images |
| Non-root user | Security |
| .dockerignore | Faster builds |
| Layer caching | Faster CI/CD |
| Distroless base | Minimal attack surface |`,

"backend-31": `**Concurrency patterns** manage parallel execution in backend systems.

### Pattern Overview
\`\`\`mermaid
graph TD
  subgraph Thread Pool
    TP[Pool Manager] --> T1[Worker 1]
    TP --> T2[Worker 2]
    TP --> T3[Worker 3]
  end
  subgraph Event Loop
    EL[Event Loop] --> CB1[Callback 1]
    EL --> CB2[Callback 2]
    EL --> IO[I/O Operations]
  end
  subgraph Actor Model
    A1[Actor A] -->|Message| A2[Actor B]
    A2 -->|Message| A3[Actor C]
  end
  style TP fill:#3498db,color:#fff
  style EL fill:#2ecc71,color:#fff
  style A1 fill:#9b59b6,color:#fff
\`\`\`

### Comparison
| Pattern | Language | Overhead | Scalability |
|---------|---------|----------|-------------|
| Thread Pool | Java, C# | Medium | Good |
| Event Loop | Node.js | Low | High I/O |
| Actors | Erlang, Akka | Low | Excellent |
| Coroutines | Go, Kotlin | Very Low | Excellent |`,

"backend-32": `**API Versioning** strategies maintain backward compatibility.

### Strategies
\`\`\`mermaid
graph TD
  C[Client Request] --> V{Versioning Strategy}
  V -->|/api/v1/users| URL[URL Path Versioning]
  V -->|Accept: v1| HDR[Header Versioning]
  V -->|?version=1| QP[Query Parameter]
  V -->|Content-Type: vnd.api.v1| MT[Media Type]
  URL --> S1[Simplest - Most Common]
  HDR --> S2[Clean URLs - Complex]
  style V fill:#9b59b6,color:#fff
  style URL fill:#2ecc71,color:#fff
\`\`\`

### Comparison
| Strategy | Pros | Cons |
|----------|------|------|
| URL Path | Simple, cacheable | URL changes |
| Header | Clean URLs | Hidden version |
| Query Param | Easy to add | Caching issues |
| Media Type | REST-correct | Complex |`,

"backend-33": `**Serverless** (AWS Lambda, Cloud Functions) runs code without managing servers.

### Cold Start Problem
\`\`\`mermaid
graph TD
  REQ[Request] --> GW[API Gateway]
  GW --> CHECK{Container Available?}
  CHECK -->|Yes - Warm| EXEC[Execute Function]
  CHECK -->|No - Cold| INIT[Initialize Runtime]
  INIT --> LOAD[Load Code/Dependencies]
  LOAD --> EXEC
  EXEC --> RES[Response]
  INIT -.->|100-1000ms penalty| COLD[Cold Start Latency]
  style COLD fill:#e74c3c,color:#fff
  style EXEC fill:#2ecc71,color:#fff
\`\`\`

### When to Use
| Scenario | Serverless? | Why |
|----------|------------|-----|
| Event processing | ✅ Yes | Pay per invocation |
| REST APIs | ✅ Yes | Auto-scaling |
| Long-running jobs | ❌ No | Timeout limits |
| Real-time streaming | ❌ No | Cold starts |`,

"backend-34": `**Database transactions** and **ACID** properties ensure data integrity.

### ACID Properties
\`\`\`mermaid
graph TD
  TXN[Transaction] --> A[Atomicity: All or Nothing]
  TXN --> C[Consistency: Valid State]
  TXN --> I[Isolation: No Interference]
  TXN --> D[Durability: Persisted]
  I --> IL{Isolation Levels}
  IL --> RU[Read Uncommitted]
  IL --> RC[Read Committed]
  IL --> RR[Repeatable Read]
  IL --> SER[Serializable]
  style TXN fill:#3498db,color:#fff
  style SER fill:#e74c3c,color:#fff
\`\`\`

### Isolation Levels
| Level | Dirty Read | Non-Repeatable | Phantom |
|-------|-----------|----------------|---------|
| Read Uncommitted | Yes | Yes | Yes |
| Read Committed | No | Yes | Yes |
| Repeatable Read | No | No | Yes |
| Serializable | No | No | No |`,

"backend-35": `**Microservices decomposition** strategies determine how to split a monolith.

### Decomposition Approaches
\`\`\`mermaid
graph TD
  MONO[Monolith] --> S{Strategy}
  S --> DDD[Domain-Driven Design]
  S --> BC[Bounded Contexts]
  S --> SV[By Business Capability]
  DDD --> U[User Service]
  DDD --> O[Order Service]
  DDD --> P[Payment Service]
  BC --> ANTI[Anti-Corruption Layer]
  ANTI --> LEGACY[Legacy System]
  style MONO fill:#95a5a6,color:#fff
  style DDD fill:#2ecc71,color:#fff
\`\`\`

### Decomposition Criteria
| Criterion | Description |
|-----------|-------------|
| Single Responsibility | One reason to change |
| Bounded Context | Clear domain boundaries |
| Data Ownership | Own its data store |
| Independent Deploy | Deploy without others |
| Team Alignment | One team per service |`,

"backend-36": `**Logging** best practices for production backend systems.

### Structured Logging Pipeline
\`\`\`mermaid
graph LR
  APP[Application] -->|JSON Logs| AGT[Log Agent/Fluentd]
  AGT --> BUF[Buffer/Queue]
  BUF --> IDX[Elasticsearch/Loki]
  IDX --> VIZ[Kibana/Grafana]
  VIZ --> ALT[Alert Manager]
  ALT --> PG[PagerDuty/Slack]
  style APP fill:#3498db,color:#fff
  style IDX fill:#f39c12,color:#fff
  style ALT fill:#e74c3c,color:#fff
\`\`\`

### Log Levels
| Level | When to Use | Example |
|-------|------------|---------|
| ERROR | Failures requiring action | DB connection failed |
| WARN | Potential issues | Retry attempt 3/5 |
| INFO | Business events | Order placed |
| DEBUG | Development detail | Query params |`,

"backend-37": `**Testing strategies** for backend systems ensure reliability.

### Testing Pyramid
\`\`\`mermaid
graph TD
  E2E[E2E Tests - Few, Slow] --> INT[Integration Tests - Some]
  INT --> UNIT[Unit Tests - Many, Fast]
  E2E --> COST[High Cost]
  INT --> COST2[Medium Cost]
  UNIT --> COST3[Low Cost]
  style E2E fill:#e74c3c,color:#fff
  style INT fill:#f39c12,color:#fff
  style UNIT fill:#2ecc71,color:#fff
\`\`\`

### Test Types
| Type | Scope | Speed | Dependencies |
|------|-------|-------|-------------|
| Unit | Single function | ms | Mocked |
| Integration | Multiple modules | seconds | Real DB |
| Contract | API boundaries | seconds | Mocked |
| E2E | Full system | minutes | All real |
| Load | Performance | minutes | All real |`,

"backend-38": `**Error handling** patterns for resilient backend services.

### Error Handling Flow
\`\`\`mermaid
graph TD
  REQ[Request] --> TRY{Try Operation}
  TRY -->|Success| RES[Response 200]
  TRY -->|Client Error| E4[400/422 + Details]
  TRY -->|Not Found| E44[404]
  TRY -->|Auth Error| E41[401/403]
  TRY -->|Server Error| RETRY{Retryable?}
  RETRY -->|Yes| BACK[Exponential Backoff]
  BACK --> TRY
  RETRY -->|No| E5[500 + Error ID]
  E5 --> LOG[Log Full Stack Trace]
  style E5 fill:#e74c3c,color:#fff
  style BACK fill:#f39c12,color:#fff
\`\`\`

### HTTP Error Categories
| Range | Category | Action |
|-------|----------|--------|
| 4xx | Client errors | Fix request |
| 5xx | Server errors | Retry/Alert |
| 429 | Rate limited | Back off |
| 503 | Unavailable | Circuit break |`,

"backend-39": `**Eventual consistency** is a consistency model where updates propagate asynchronously.

### Consistency Spectrum
\`\`\`mermaid
graph LR
  STRONG[Strong Consistency] --> LIN[Linearizable]
  LIN --> SEQ[Sequential]
  SEQ --> CAUSAL[Causal]
  CAUSAL --> EVEN[Eventual]
  STRONG -.->|Lower Performance| STRONG
  EVEN -.->|Higher Performance| EVEN
  style STRONG fill:#e74c3c,color:#fff
  style EVEN fill:#2ecc71,color:#fff
\`\`\`

### Trade-offs
| Model | Latency | Availability | Use Case |
|-------|---------|-------------|----------|
| Strong | High | Lower | Banking |
| Causal | Medium | Medium | Social feeds |
| Eventual | Low | Highest | Shopping cart |`,

"backend-40": `**Secrets management** securely stores and rotates credentials.

### Secrets Flow
\`\`\`mermaid
graph TD
  APP[Application] -->|Request Secret| VM[Vault/KMS]
  VM -->|Authenticate| AUTH[Identity Verification]
  AUTH -->|Policy Check| POL[Access Policy]
  POL -->|Authorized| SEC[Return Secret]
  POL -->|Denied| DENY[403 Denied]
  VM --> ROT[Auto Rotation]
  ROT -->|New Secret| DB[(Database)]
  ROT -->|Update| APP
  style VM fill:#f39c12,color:#fff
  style ROT fill:#e74c3c,color:#fff
\`\`\`

### Tools Comparison
| Tool | Type | Best For |
|------|------|----------|
| HashiCorp Vault | Self-hosted | Full control |
| AWS Secrets Manager | Managed | AWS-native |
| Azure Key Vault | Managed | Azure-native |
| Doppler | SaaS | Simple setup |`,

"backend-41": `**Horizontal vs Vertical scaling** approaches for backend growth.

### Scaling Comparison
\`\`\`mermaid
graph TD
  subgraph Vertical Scaling
    VS[Single Server] -->|More CPU/RAM| VS2[Bigger Server]
  end
  subgraph Horizontal Scaling
    HS1[Server 1] --> LB[Load Balancer]
    HS2[Server 2] --> LB
    HS3[Server 3] --> LB
    HS4[Server 4 - NEW] --> LB
  end
  style VS fill:#e74c3c,color:#fff
  style LB fill:#2ecc71,color:#fff
\`\`\`

### Comparison
| Aspect | Vertical | Horizontal |
|--------|----------|-----------|
| Limit | Hardware max | Unlimited |
| Cost | Exponential | Linear |
| Downtime | Required | Zero |
| Complexity | Low | High |
| State | Easy | Needs shared state |`,

"backend-42": `**Health checks** ensure service reliability in containerized environments.

### Health Check Types
\`\`\`mermaid
graph TD
  HC[Health Checker] --> L[Liveness: Is it running?]
  HC --> R[Readiness: Can it serve?]
  HC --> S[Startup: Is it initialized?]
  L -->|Fail| RESTART[Restart Container]
  R -->|Fail| REMOVE[Remove from LB]
  S -->|Fail| WAIT[Keep Waiting]
  R -->|Pass| ADD[Add to LB]
  style L fill:#e74c3c,color:#fff
  style R fill:#f39c12,color:#fff
  style S fill:#3498db,color:#fff
\`\`\`

### Endpoint Design
| Check | Path | Validates |
|-------|------|-----------|
| Liveness | /healthz | Process alive |
| Readiness | /ready | DB + Cache + Deps |
| Startup | /startup | Init complete |`,

"backend-43": `**Background job processing** handles long-running tasks asynchronously.

### Job Queue Architecture
\`\`\`mermaid
graph TD
  API[API Server] -->|Enqueue| Q[(Job Queue - Redis/SQS)]
  Q --> W1[Worker 1]
  Q --> W2[Worker 2]
  Q --> W3[Worker 3]
  W1 -->|Success| DONE[Mark Complete]
  W1 -->|Failure| RETRY[Retry Queue]
  RETRY -->|Max retries| DLQ[Dead Letter Queue]
  DLQ --> ALERT[Alert/Manual Review]
  style Q fill:#d32f2f,color:#fff
  style DLQ fill:#f39c12,color:#fff
\`\`\`

### Frameworks
| Framework | Language | Features |
|-----------|---------|----------|
| Sidekiq | Ruby | Redis-backed, retries |
| Celery | Python | Distributed, scheduling |
| BullMQ | Node.js | Redis, rate limiting |
| Temporal | Any | Durable execution |`,

"backend-44": `**Data serialization** formats impact API performance and interoperability.

### Format Comparison
\`\`\`mermaid
graph TD
  DATA[Data Object] --> JSON[JSON - Human readable]
  DATA --> PB[Protobuf - Binary, fast]
  DATA --> AVRO[Avro - Schema evolution]
  DATA --> MSG[MessagePack - Compact JSON]
  JSON -->|1x speed| USE1[REST APIs]
  PB -->|10x speed| USE2[gRPC, Internal]
  AVRO -->|5x speed| USE3[Kafka, Data Pipeline]
  style JSON fill:#f39c12,color:#fff
  style PB fill:#2ecc71,color:#fff
  style AVRO fill:#3498db,color:#fff
\`\`\`

### Comparison
| Format | Human Readable | Size | Schema | Speed |
|--------|---------------|------|--------|-------|
| JSON | Yes | Large | Optional | Slow |
| Protobuf | No | Small | Required | Fast |
| Avro | No | Small | Required | Fast |
| MessagePack | No | Medium | No | Medium |`,

"backend-45": `**Feature flags** enable safe deployments and A/B testing.

### Feature Flag Architecture
\`\`\`mermaid
graph TD
  APP[Application] -->|Check Flag| SDK[Feature Flag SDK]
  SDK -->|Evaluate| FS[Flag Service/LaunchDarkly]
  FS --> RULES{Rules Engine}
  RULES -->|User in 10%| ON[Feature ON]
  RULES -->|User in 90%| OFF[Feature OFF]
  RULES -->|Beta users| BETA[Feature ON]
  FS --> CACHE[Local Cache]
  style FS fill:#9b59b6,color:#fff
  style RULES fill:#f39c12,color:#fff
\`\`\`

### Flag Types
| Type | Purpose | Lifetime |
|------|---------|----------|
| Release | Gradual rollout | Days |
| Experiment | A/B testing | Weeks |
| Ops | Kill switch | Permanent |
| Permission | User entitlement | Permanent |`,

"backend-46": `**Webhook** delivery systems provide reliable event notifications to external systems.

### Webhook Delivery
\`\`\`mermaid
sequenceDiagram
  participant S as Your Service
  participant Q as Delivery Queue
  participant R as Recipient Server
  S->>Q: Enqueue webhook event
  Q->>R: POST /webhook (attempt 1)
  R-->>Q: 500 Error
  Note over Q: Wait 10s (exponential backoff)
  Q->>R: POST /webhook (attempt 2)
  R-->>Q: 200 OK
  Q->>S: Delivery confirmed
\`\`\`

### Best Practices
| Practice | Purpose |
|----------|---------|
| HMAC signing | Verify authenticity |
| Retry with backoff | Handle failures |
| Idempotency key | Prevent duplicates |
| Timeout (5-30s) | Prevent hanging |
| Dead letter queue | Failed deliveries |`,

"backend-47": `**DNS** resolution is the first step in every backend request.

### DNS Resolution Flow
\`\`\`mermaid
graph TD
  C[Client Browser] -->|1. Query| LR[Local Resolver Cache]
  LR -->|Cache Miss| RR[Recursive Resolver]
  RR -->|2. Query| ROOT[Root DNS Server]
  ROOT -->|3. Refer to .com| TLD[TLD Server]
  TLD -->|4. Refer to auth| AUTH[Authoritative NS]
  AUTH -->|5. IP Address| RR
  RR -->|6. Cache + Return| C
  C -->|7. Connect| SRV[Web Server]
  style ROOT fill:#e74c3c,color:#fff
  style AUTH fill:#2ecc71,color:#fff
\`\`\`

### Record Types
| Type | Purpose | Example |
|------|---------|---------|
| A | IPv4 address | 1.2.3.4 |
| AAAA | IPv6 address | ::1 |
| CNAME | Alias | www → example.com |
| MX | Mail server | mail.example.com |
| TXT | Verification | SPF, DKIM |`,

"backend-48": `**SQL query optimization** techniques for high-performance databases.

### Query Execution Plan
\`\`\`mermaid
graph TD
  Q[SQL Query] --> PARSE[Parser]
  PARSE --> OPT[Query Optimizer]
  OPT -->|Cost-based| PLAN[Execution Plan]
  PLAN --> SCAN{Access Method}
  SCAN -->|Index Scan| IDX[B-Tree Lookup O(log n)]
  SCAN -->|Seq Scan| SEQ[Full Table O(n)]
  SCAN -->|Index Only| ION[Covering Index]
  IDX --> JOIN[Join Strategy]
  JOIN --> RESULT[Result Set]
  style SEQ fill:#e74c3c,color:#fff
  style IDX fill:#2ecc71,color:#fff
  style ION fill:#3498db,color:#fff
\`\`\`

### Optimization Checklist
| Technique | Impact |
|-----------|--------|
| Add proper indexes | 100x+ improvement |
| Avoid SELECT * | Reduce I/O |
| Use EXPLAIN ANALYZE | Find bottlenecks |
| Batch operations | Reduce round trips |
| Connection pooling | Reduce overhead |`,

"backend-49": `**Middleware** pattern provides a pipeline for request/response processing.

### Middleware Pipeline
\`\`\`mermaid
graph LR
  REQ[Request] --> M1[CORS]
  M1 --> M2[Auth]
  M2 --> M3[Rate Limit]
  M3 --> M4[Logging]
  M4 --> M5[Validation]
  M5 --> H[Route Handler]
  H --> M5R[Validation]
  M5R --> M4R[Logging]
  M4R --> M3R[Rate Limit]
  M3R --> M2R[Auth]
  M2R --> M1R[CORS]
  M1R --> RES[Response]
  style REQ fill:#3498db,color:#fff
  style H fill:#2ecc71,color:#fff
  style RES fill:#3498db,color:#fff
\`\`\`

### Common Middleware
| Middleware | Purpose | Order |
|-----------|---------|-------|
| CORS | Cross-origin | First |
| Auth | Verify identity | Early |
| Rate Limit | Throttle | Before handler |
| Validation | Input check | Before handler |
| Error Handler | Catch errors | Last |`,

"backend-50": `**NoSQL database** types serve different data access patterns.

### NoSQL Categories
\`\`\`mermaid
graph TD
  NOSQL[NoSQL Databases] --> DOC[Document Store]
  NOSQL --> KV[Key-Value Store]
  NOSQL --> COL[Column-Family]
  NOSQL --> GRAPH[Graph Database]
  DOC --> MONGO[MongoDB, CouchDB]
  KV --> REDIS[Redis, DynamoDB]
  COL --> CASS[Cassandra, HBase]
  GRAPH --> NEO[Neo4j, ArangoDB]
  style DOC fill:#2ecc71,color:#fff
  style KV fill:#e74c3c,color:#fff
  style COL fill:#3498db,color:#fff
  style GRAPH fill:#9b59b6,color:#fff
\`\`\`

### When to Use
| Type | Best For | Example |
|------|---------|---------|
| Document | Flexible schema | Product catalog |
| Key-Value | Caching, sessions | User sessions |
| Column-Family | Time series, analytics | IoT data |
| Graph | Relationships | Social network |`
};

backend.forEach(q => { if (answers[q.id]) q.answer = answers[q.id]; });
fs.writeFileSync('./src/data/roadmap-data.json', JSON.stringify(data, null, 2));
console.log('Backend 26-50 injected');
