import json
import os

filepath = 'c:/projects/roadmap/scratch/system_design_100.json'

with open(filepath, 'r') as f:
    data = json.load(f)

new_questions = [
    {
        "id": "system-design-91",
        "question": "Eventual Consistency vs Strong Consistency: What is the difference?",
        "answer": """Consistency models define the rules for how data updates are seen by different nodes in a distributed system.

### 1. Strong Consistency
After an update completes, any subsequent access will return the updated value.
- **Pros**: Easy to reason about, no stale data.
- **Cons**: High latency (must wait for all nodes to agree), low availability if a partition occurs.
- **Example**: RDBMS, systems using Paxos/Raft.

### 2. Eventual Consistency
If no new updates are made to a given piece of data, eventually all accesses to that data will return the last updated value.
- **Pros**: Low latency, high availability.
- **Cons**: Clients may read stale data for a period.
- **Example**: DNS, Cassandra, DynamoDB.

### Summary
- **Strong**: Immediate consistency, slower.
- **Eventual**: Delayed consistency, faster.""",
        "difficulty": "Easy",
        "tags": [
          "Consistency",
          "Distributed Systems",
          "CAP Theorem"
        ]
    },
    {
        "id": "system-design-92",
        "question": "What is 'Read Your Own Writes' Consistency?",
        "answer": """**Read Your Own Writes** (or read-after-write) consistency is a guarantee that if a process modifies a data item, any subsequent read by the same process will return the updated value.

### The Problem
In an eventually consistent system, you might post a comment, refresh the page, and not see your comment because the read went to a replica that hadn't received the update yet. This is a bad user experience.

### How to achieve it
1. **Sticky Sessions**: Route requests from the same user to the same server/replica.
2. **Read from Master**: Always read from the master node for data that the user recently modified.
3. **Client-side tracking**: Keep track of the latest version on the client and wait for the backend to catch up.""",
        "difficulty": "Medium",
        "tags": [
          "Consistency",
          "Read Your Own Writes",
          "User Experience"
        ]
    },
    {
        "id": "system-design-93",
        "question": "What are Monotonic Reads?",
        "answer": """**Monotonic Reads** is a consistency guarantee that if a process reads the value of a data item, any successive reads on that data item by the same process will always return that same value or a more recent value.

### The Problem
In a distributed system, a user might read from Replica 1 (gets new data), then read from Replica 2 (gets old data because of replication lag). The user feels like they are moving backward in time.

### Guarantee
Monotonic reads guarantee that a user will not see data flip-flop between old and new values. Once you see a certain version of data, you will never see an older version.""",
        "difficulty": "Hard",
        "tags": [
          "Consistency",
          "Monotonic Reads",
          "Distributed Systems"
        ]
    },
    {
        "id": "system-design-94",
        "question": "What is a Quorum in Distributed Systems?",
        "answer": """A **Quorum** is the minimum number of votes that a distributed transaction has to obtain in order to be allowed to perform an operation in a distributed system.

### Formula
In a system with $N$ replicas:
- **Write Quorum ($W$)**: Number of nodes that must acknowledge a write.
- **Read Quorum ($R$)**: Number of nodes that must respond to a read.

To ensure strong consistency, the following condition must be met:
$$W + R > N$$

This ensures that the read set and the write set always overlap, so a read will always see the latest write.

### Example
If $N=3$, we can set $W=2$ and $R=2$. ($2+2 > 3$). This guarantees strong consistency.""",
        "difficulty": "Hard",
        "tags": [
          "Quorum",
          "Consistency",
          "Distributed Systems"
        ]
    },
    {
        "id": "system-design-95",
        "question": "Compare Leader-Follower vs Leaderless Replication.",
        "answer": """These are two strategies for replicating data across nodes.

### 1. Leader-Follower (Master-Slave)
One node is designated as the leader. All writes go to the leader. The leader sends updates to followers. Reads can go to any node.
- **Pros**: Simple conflict resolution (leader decides).
- **Cons**: Leader is a single point of failure for writes.

### 2. Leaderless Replication
Clients send writes to several nodes. Reads are also sent to several nodes.
- **Pros**: No single point of failure. High write availability.
- **Cons**: Complex conflict resolution (clients or servers must resolve data conflicts).
- **Example**: DynamoDB, Cassandra.

### Summary
- **Leader-Follower**: Centralized control.
- **Leaderless**: Decentralized control.""",
        "difficulty": "Hard",
        "tags": [
          "Replication",
          "Leader-Follower",
          "Leaderless"
        ]
    },
    {
        "id": "system-design-96",
        "question": "What is the Split-Brain Problem and how do you solve it?",
        "answer": """The **Split-Brain Problem** occurs in a distributed system when a cluster of nodes is divided by a network partition, and both sub-clusters believe they are the active cluster and start modifying data.

### The Danger
Data corruption and inconsistency because both sides are making conflicting updates.

### Solutions
1. **Quorum**: A sub-cluster can only accept writes if it has a majority of nodes (e.g., more than $N/2$). The minority side stops accepting writes.
2. **Fencing (STONITH)**: "Shoot The Other Node In The Head". A mechanism to actively disable the other node if a split is suspected.
3. **Tie-breaker node**: An external node or service (like ZooKeeper) that determines which side is active.""",
        "difficulty": "Hard",
        "tags": [
          "Split-Brain",
          "Distributed Systems",
          "Consensus"
        ]
    },
    {
        "id": "system-design-97",
        "question": "Client-side vs Server-side Service Discovery: What is the difference?",
        "answer": """Service discovery helps services find the network location (IP/Port) of other services.

### 1. Client-Side Discovery
The client queries a Service Registry (like Consul or Netflix Eureka) to find the location of a service, and then calls the service directly.
- **Pros**: Client knows about all available instances and can do intelligent load balancing.
- **Cons**: Couples the client with the service registry.

### 2. Server-Side Discovery
The client makes a request to a Load Balancer. The Load Balancer queries the Service Registry and routes the request to an available instance.
- **Pros**: Client doesn't need to know about discovery. Simple client code.
- **Cons**: More network hops. Load balancer is a critical component.

### Summary
- **Client-Side**: Client finds the service.
- **Server-Side**: Load Balancer finds the service.""",
        "difficulty": "Medium",
        "tags": [
          "Service Discovery",
          "Microservices",
          "Load Balancing"
        ]
    },
    {
        "id": "system-design-98",
        "question": "What are common API Versioning Strategies?",
        "answer": """API versioning is crucial for maintaining backward compatibility when APIs change.

### Strategies

#### 1. URL Versioning
The version is part of the URL path.
- `https://api.example.com/v1/users`
- **Pros**: Clear, easy to use.
- **Cons**: Pollutes the URI space.

#### 2. Query Parameter Versioning
The version is specified as a query parameter.
- `https://api.example.com/users?version=1`

#### 3. Custom Header Versioning
The version is specified in a custom HTTP header.
- `Accept-Version: v1`
- **Pros**: Keeps URLs clean.

#### 4. Accept Header (Media Type) Versioning
The version is specified in the Accept header.
- `Accept: application/vnd.example.v1+json`

### Summary
URL versioning is the most common and easiest to understand, while Header versioning is often considered more "RESTful".""",
        "difficulty": "Easy",
        "tags": [
          "API Design",
          "Versioning",
          "REST"
        ]
    },
    {
        "id": "system-design-99",
        "question": "Compare OAuth 2.0 vs JWT.",
        "answer": """These are two different things often used together.

### OAuth 2.0
An **authorization framework** that enables applications to obtain limited access to user accounts on an HTTP service.
- It defines *how* to get a token.
- It involves roles: Resource Owner, Client, Authorization Server, Resource Server.

### JWT (JSON Web Token)
An open standard that defines a compact and self-contained way for securely transmitting information between parties as a JSON object.
- It is a **token format**.
- It can be used as the token generated by the OAuth 2.0 process.

### Summary
- **OAuth 2.0**: The protocol for authorization.
- **JWT**: The format of the token used to prove authorization.""",
        "difficulty": "Medium",
        "tags": [
          "Security",
          "OAuth 2.0",
          "JWT"
        ]
    },
    {
        "id": "system-design-100",
        "question": "Compare Cross-Site Scripting (XSS) vs Cross-Site Request Forgery (CSRF).",
        "answer": """Both are common web security vulnerabilities, but they work differently.

### 1. XSS (Cross-Site Scripting)
An attacker injects malicious scripts into content that is then served to other users.
- **Goal**: Steal session cookies, deface websites, or redirect users.
- **Mechanism**: Exploits the trust a user has in a particular site.
- **Prevention**: Sanitize inputs, escape outputs, use Content Security Policy (CSP).

### 2. CSRF (Cross-Site Request Forgery)
An attacker forces an end user to execute unwanted actions on a web application in which they are currently authenticated.
- **Goal**: State-changing requests (e.g., change password, transfer funds).
- **Mechanism**: Exploits the trust a site has in the user's browser (e.g., cookies are sent automatically).
- **Prevention**: Use Anti-CSRF tokens, SameSite cookies.

### Summary
- **XSS**: Malicious code runs on the victim's browser.
- **CSRF**: Victim's browser makes a malicious request to a site they are logged into.""",
        "difficulty": "Medium",
        "tags": [
          "Security",
          "XSS",
          "CSRF"
        ]
    }
]

data.extend(new_questions)

with open(filepath, 'w') as f:
    json.dump(data, f, indent=2)

print(f"Appended {len(new_questions)} questions. Total: {len(data)}")
