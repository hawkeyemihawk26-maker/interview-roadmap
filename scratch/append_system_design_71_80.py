import json
import os

filepath = 'c:/projects/roadmap/scratch/system_design_100.json'

with open(filepath, 'r') as f:
    data = json.load(f)

new_questions = [
    {
        "id": "system-design-71",
        "question": "Database Sharding vs Database Replication: What is the difference?",
        "answer": """Both are techniques to scale databases, but they solve different problems.

### Database Replication
Creates copies of the same data on multiple servers.
- **Goal**: High Availability, Fault Tolerance, Scaling Reads.
- **How**: Writes go to Master, reads can go to Slaves.
- **Data**: Every node has the *same* data.

### Database Sharding
Splits data into smaller chunks (shards) and distributes them across multiple servers.
- **Goal**: Scaling Writes, Handling massive datasets that don't fit on one machine.
- **How**: Data is partitioned based on a key.
- **Data**: Each node has a *different* subset of data.

### Summary

| Feature | Replication | Sharding |
| :--- | :--- | :--- |
| **Data on Node** | Identical | Different |
| **Main Benefit** | Availability | Capacity / Write Scale |
| **Complexity** | Low to Medium | High |""",
        "difficulty": "Medium",
        "tags": [
          "Sharding",
          "Replication",
          "Database Scale"
        ]
    },
    {
        "id": "system-design-72",
        "question": "Compare CAP Theorem vs ACID Properties.",
        "answer": """These are two different concepts in database theory.

### ACID (Single Node focus)
Focuses on transaction integrity and data consistency in a single database.
- **A**tomicity: All or nothing.
- **C**onsistency: Moves from one valid state to another.
- **I**solation: Transactions don't interfere.
- **D**urability: Committed data is safe.

### CAP (Distributed System focus)
Focuses on trade-offs in distributed systems where network partitions are possible.
- **C**onsistency: All nodes see the same data at the same time.
- **A**vailability: Every request gets a response.
- **P**artition Tolerance: Operates despite network failure.

### The Confusion
The "C" in ACID is about database rules (integrity constraints), while the "C" in CAP is about all nodes having the same data at the same time (linearizability).

### Summary
- **ACID**: Transactional safety.
- **CAP**: Distributed trade-offs.""",
        "difficulty": "Hard",
        "tags": [
          "CAP Theorem",
          "ACID",
          "Database"
        ]
    },
    {
        "id": "system-design-73",
        "question": "What is the Two-Phase Commit (2PC) protocol?",
        "answer": """**Two-Phase Commit (2PC)** is a type of atomic commitment protocol used in distributed systems to ensure all nodes commit or abort a transaction together.

### How it Works
It involves a **Coordinator** and multiple **Participants**.

#### Phase 1: Prepare Phase
1. Coordinator sends a `PREPARE` message to all participants.
2. Participants execute the transaction locally (but don't commit) and reply `VOTE_COMMIT` or `VOTE_ABORT`.

#### Phase 2: Commit Phase
1. If all participants voted to commit, Coordinator sends `COMMIT`.
2. If any participant voted to abort (or timed out), Coordinator sends `ROLLBACK`.

### Drawbacks
- **Blocking**: If the coordinator fails, participants are left in doubt and hold locks.
- **Performance**: High latency due to multiple network round trips.

### Visual

```mermaid
sequenceDiagram
    participant C as Coordinator
    participant P as Participant
    
    C->>P: 1. Prepare?
    P-->>C: 1. Ready to Commit
    C->>P: 2. Commit!
    P-->>C: 2. Done
```""",
        "difficulty": "Hard",
        "tags": [
          "2PC",
          "Distributed Transactions",
          "Consensus"
        ]
    },
    {
        "id": "system-design-74",
        "question": "What is the Three-Phase Commit (3PC) protocol and how does it improve on 2PC?",
        "answer": """**Three-Phase Commit (3PC)** is an extension of 2PC designed to be non-blocking.

### How it improves on 2PC
2PC blocks if the coordinator fails after participants have agreed to commit. 3PC adds a third phase called **Pre-Commit** to remove this blocking behavior.

### Phases
1. **Can-Commit**: Coordinator asks if everyone can commit.
2. **Pre-Commit**: Coordinator tells everyone to prepare to commit. At this point, if the coordinator fails, participants can still decide to commit because they know everyone else was ready.
3. **Do-Commit**: Final commit.

### Why it's rarely used
While it solves the blocking problem of 2PC, it requires more network messages and is still vulnerable to network partitions. In practice, protocols like **Raft** or **Paxos** are preferred for consensus.""",
        "difficulty": "Hard",
        "tags": [
          "3PC",
          "Distributed Transactions",
          "Consensus"
        ]
    },
    {
        "id": "system-design-75",
        "question": "What is a Vector Clock and what problem does it solve?",
        "answer": """A **Vector Clock** is a data structure used for determining the partial ordering of events in a distributed system and detecting causality violations.

### The Problem
In a distributed system with no global clock, it's hard to tell which event happened first. Traditional timestamps don't work because server clocks drift.

### How it Works
Each node maintains a vector (list) of counters, one for each node in the system.
- When a node does work, it increments its own counter.
- When it sends a message, it includes its vector.
- Receiving nodes update their vector by taking the maximum of each element.

### Use Case
Detecting conflicts in data replication (e.g., in Amazon Dynamo or Riak). If two updates have vector clocks that are not strictly greater than one another, a conflict has occurred and must be resolved.

### Visual
`[NodeA: 1, NodeB: 2]` vs `[NodeA: 2, NodeB: 1]` -> Conflict!""",
        "difficulty": "Hard",
        "tags": [
          "Vector Clock",
          "Time",
          "Distributed Systems"
        ]
    },
    {
        "id": "system-design-76",
        "question": "What are Lamport Timestamps?",
        "answer": """**Lamport Timestamps** are a simple logical clock algorithm used to determine the order of events in a distributed computer system.

### How it Works
1. Each process maintains a single local counter.
2. Before executing an event, increment the counter.
3. When sending a message, include the counter value.
4. On receiving a message, set the local counter to `max(local_counter, message_counter) + 1`.

### Limitation
Lamport timestamps provide a total ordering of events, but they do not capture **causality**. If $A \rightarrow B$, then $L(A) < L(B)$. But $L(A) < L(B)$ does not mean $A$ caused $B$. Vector clocks are needed for causality.

### Summary
Good for creating a unique, ordered sequence of events across nodes, but not for conflict detection.""",
        "difficulty": "Hard",
        "tags": [
          "Lamport Timestamps",
          "Logical Clocks",
          "Distributed Systems"
        ]
    },
    {
        "id": "system-design-77",
        "question": "What is the Paxos Algorithm (High Level)?",
        "answer": """**Paxos** is a family of protocols for solving consensus in a network of unreliable processors.

### The Goal
To get a group of nodes to agree on a single value (e.g., who is the leader, or what is the next log entry).

### Roles
- **Proposers**: Suggest values.
- **Acceptors**: Vote on values.
- **Learners**: Learn the chosen value.

### Steps
1. **Prepare**: Proposer sends a proposal number to Acceptors.
2. **Promise**: Acceptors promise not to accept lower proposal numbers.
3. **Accept**: Proposer sends the value.
4. **Accepted**: Acceptors accept the value if it meets conditions.

### Reputation
Paxos is notoriously difficult to understand and implement correctly. Raft was designed as a more understandable alternative.""",
        "difficulty": "Hard",
        "tags": [
          "Paxos",
          "Consensus",
          "Distributed Systems"
        ]
    },
    {
        "id": "system-design-78",
        "question": "What is the Raft Consensus Algorithm (High Level)?",
        "answer": """**Raft** is a consensus algorithm designed as an alternative to Paxos. It is meant to be more understandable than Paxos while being equivalent in security and performance.

### Key Concepts
1. **Leader Election**: Uses randomized timers to elect a leader.
2. **Log Replication**: Leader accepts log entries from clients and replicates them across the cluster.
3. **Safety**: Ensures that if any server has applied a particular log entry to its state machine, then no other server may apply a different command for the same log index.

### States
- **Leader**: Handles all client requests.
- **Follower**: Passive, responds to requests from leaders and candidates.
- **Candidate**: Used to elect a new leader.

### Used in
Etcd (Kubernetes), Consul.""",
        "difficulty": "Hard",
        "tags": [
          "Raft",
          "Consensus",
          "Distributed Systems"
        ]
    },
    {
        "id": "system-design-79",
        "question": "What is Apache ZooKeeper and what are its common use cases?",
        "answer": """**Apache ZooKeeper** is a centralized service for maintaining configuration information, naming, providing distributed synchronization, and providing group services.

### Key Features
- **Hierarchical Namespace**: Looks like a file system (ZNodes).
- **Watches**: Clients can be notified of changes to a ZNode.
- **Ephemeral Nodes**: Nodes that disappear when the client disconnects (great for heartbeat/liveness).

### Use Cases
1. **Leader Election**: Ephemeral nodes can be used to elect a leader.
2. **Service Discovery**: Storing IP addresses of services.
3. **Configuration Management**: Centralized config that services can watch for updates.
4. **Distributed Locks**: Coordinating access to resources.

### Used by
Kafka, Hadoop, HBase.""",
        "difficulty": "Medium",
        "tags": [
          "ZooKeeper",
          "Coordination",
          "Distributed Systems"
        ]
    },
    {
        "id": "system-design-80",
        "question": "Redis Sentinel vs Redis Cluster: What is the difference?",
        "answer": """Both provide high availability for Redis, but they work differently.

### Redis Sentinel
Provides high availability for a master-slave setup.
- **Function**: Monitors master and slave instances, notifies, and handles automatic failover if the master goes down.
- **Data**: All data fits on a single master.
- **Best For**: Read-heavy workloads where data fits on one machine.

### Redis Cluster
Provides data sharding (partitioning) across multiple Redis nodes.
- **Function**: Automatically splits data across multiple master nodes.
- **Data**: Data is distributed across nodes (sharded).
- **Best For**: Write-heavy workloads or when data exceeds the memory of a single machine.

### Summary
- **Sentinel**: Availability (No Sharding).
- **Cluster**: Sharding + Availability.""" ,
        "difficulty": "Hard",
        "tags": [
          "Redis",
          "Sentinel",
          "Cluster"
        ]
    }
]

data.extend(new_questions)

with open(filepath, 'w') as f:
    json.dump(data, f, indent=2)

print(f"Appended {len(new_questions)} questions. Total: {len(data)}")
