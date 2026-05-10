import json

filepath = 'c:/projects/roadmap/scratch/system_design_100.json'

with open(filepath, 'r') as f:
    data = json.load(f)

# Create a map for easy lookup
data_map = {item['id']: item for item in data}

# Question 71
if 'system-design-71' in data_map:
    data_map['system-design-71']['answer'] += """

### Visual

```mermaid
graph TD
    subgraph Replication
    M[(Master)] -->|Replicates| S1[(Slave 1)]
    M -->|Replicates| S2[(Slave 2)]
    end
    subgraph Sharding
    U[User] -->|Key A-M| Shard1[(Shard 1)]
    U -->|Key N-Z| Shard2[(Shard 2)]
    end
```"""

# Question 72
if 'system-design-72' in data_map:
    data_map['system-design-72']['answer'] += """

### Visual

```mermaid
graph TD
    subgraph CAP (Distributed)
    C[Consistency] --- A[Availability]
    A --- P[Partition Tolerance]
    P --- C
    end
    subgraph ACID (Single DB)
    Atomicity --- Consistency_ACID[Consistency]
    Consistency_ACID --- Isolation
    Isolation --- Durability
    end
```"""

# Question 74
if 'system-design-74' in data_map:
    data_map['system-design-74']['answer'] += """

### Visual

```mermaid
sequenceDiagram
    participant C as Coordinator
    participant P as Participant
    
    C->>P: 1. Can-Commit?
    P-->>C: Yes
    C->>P: 2. Pre-Commit!
    P-->>C: Prepared
    C->>P: 3. Do-Commit!
    P-->>C: Done
```"""

# Question 75
if 'system-design-75' in data_map:
    data_map['system-design-75']['answer'] += """

### Visual

```mermaid
graph LR
    A[Node A: 1,0] -->|Send| B[Node B: 1,1]
    B -->|Update| C[Node A: 2,1]
    Note over A,C: Vector clocks track causal history
```"""

# Question 76
if 'system-design-76' in data_map:
    data_map['system-design-76']['answer'] += """

### Visual

```mermaid
graph LR
    P1[Process 1: C=1] -->|Send C=1| P2[Process 2: C=0]
    Note over P2: Receives 1. Updates C = max(0,1)+1 = 2
```"""

# Question 77
if 'system-design-77' in data_map:
    data_map['system-design-77']['answer'] += """

### Visual

```mermaid
graph TD
    P[Proposer] -->|1. Prepare| A[Acceptor]
    A -->|2. Promise| P
    P -->|3. Accept| A
    A -->|4. Accepted| L[Learner]
```"""

# Question 78
if 'system-design-78' in data_map:
    data_map['system-design-78']['answer'] += """

### Visual

```mermaid
stateDiagram-v2
    [*] --> Follower
    Follower --> Candidate: Timeout
    Candidate --> Candidate: Timeout (New Term)
    Candidate --> Leader: Votes Received
    Leader --> Follower: Higher Term Seen
    Candidate --> Follower: Higher Term Seen
```"""

# Question 79
if 'system-design-79' in data_map:
    data_map['system-design-79']['answer'] += """

### Visual

```mermaid
graph TD
    Root[/] --> App1[app1]
    Root --> App2[app2]
    App1 --> Config[config]
    App1 --> Workers[workers]
    Workers --> W1[worker-1]
    Workers --> W2[worker-2]
```"""

# Question 80
if 'system-design-80' in data_map:
    data_map['system-design-80']['answer'] += """

### Visual

```mermaid
graph TD
    subgraph Sentinel
    Master[(Master)] --- Slave[(Slave)]
    S[Sentinel] -.->|Monitors| Master
    end
    subgraph Cluster
    Node1[(Node 1: Shard A)] --- Node2[(Node 2: Shard B)]
    Node2 --- Node3[(Node 3: Shard C)]
    end
```"""

# Question 81
if 'system-design-81' in data_map:
    data_map['system-design-81']['answer'] += """

### Visual

```mermaid
graph TD
    A((Node A)) -->|Gossip| B((Node B))
    B -->|Gossip| D((Node D))
    A -->|Gossip| C((Node C))
    C -->|Gossip| E((Node E))
```"""

# Question 82
if 'system-design-82' in data_map:
    data_map['system-design-82']['answer'] += """

### Visual

```mermaid
graph LR
    Worker1[Worker 1] -->|Heartbeat| Master[Master Node]
    Worker2[Worker 2] -->|Heartbeat| Master
    Worker3[Worker 3 (Down)] -.-x|No Heartbeat| Master
    style Worker3 fill:#ef4444,color:#fff
```"""

# Question 83
if 'system-design-83' in data_map:
    data_map['system-design-83']['answer'] += """

### Visual

```mermaid
graph TD
    In[Incoming Bursty Traffic] --> Bucket[Leaky Bucket]
    Bucket -->|Constant Rate| Out[Processed Traffic]
    Bucket -->|Overflow| Drop[Dropped Requests]
```"""

# Question 84
if 'system-design-84' in data_map:
    data_map['system-design-84']['answer'] += """

### Visual

```mermaid
graph TD
    Gen[Token Generator] -->|Fixed Rate| Bucket[Token Bucket]
    Req[Incoming Request] -->|Consumes Token| Bucket
    Bucket -->|Allowed| Process[Process Request]
    Bucket -->|No Tokens| Drop[Rate Limited]
```"""

# Question 87
if 'system-design-87' in data_map:
    data_map['system-design-87']['answer'] += """

### Visual

```mermaid
graph TD
    subgraph App
    Req1[Request A] --> Pool1[Thread Pool 1]
    Req2[Request B] --> Pool2[Thread Pool 2]
    Pool1 --> DB[(Database)]
    Pool2 --> API[External API]
    end
    Note over Pool2: If API is slow, only Pool 2 is exhausted
```"""

# Question 88
if 'system-design-88' in data_map:
    data_map['system-design-88']['answer'] += """

### Visual

```mermaid
graph LR
    Try1[Try 1] -->|Wait 1s| Try2[Try 2]
    Try2 -->|Wait 2s| Try3[Try 3]
    Try3 -->|Wait 4s| Try4[Try 4]
```"""

# Question 90
if 'system-design-90' in data_map:
    data_map['system-design-90']['answer'] += """

### Visual

```mermaid
graph TD
    Cloud[Central Cloud] --> Edge[Edge Servers/CDNs]
    Edge --> Devices[IoT / Users / Cars]
    style Edge fill:#10b981,color:#fff
```"""

# Write back to file
with open(filepath, 'w') as f:
    json.dump(data, f, indent=2)

print("Updated questions 71-90 with diagrams.")
