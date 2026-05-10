import json
import os

filepath = 'c:/projects/roadmap/scratch/system_design_100.json'

with open(filepath, 'r') as f:
    data = json.load(f)

new_questions = [
    {
        "id": "system-design-11",
        "question": "How do you design a Proximity Service (like Yelp or Tinder swipe)?",
        "answer": """**Proximity Service** involves finding nearby points of interest (restaurants, users) based on a given location (latitude, longitude).

### Key Challenge
Querying a traditional database for "points within X miles" using standard indexes is slow because it requires a 2D range query.

### Solutions
1. **Geohash**: Divides the world into a grid. Each grid has a base32 string ID. Longer string = smaller area. You can find neighbors by looking at strings with common prefixes.
2. **QuadTree**: A tree data structure where each node has exactly four children. Good for in-memory searching.
3. **Google S2**: Projects the sphere onto a cube and uses Hilbert curves.

### Architecture

```mermaid
graph TD
    U[User] --> API[Proximity API]
    API --> G[Geohash Index / Redis]
    API --> DB[(Location DB)]
    style G fill:#f59e0b,color:#fff
```

### Database Choice
- Use **PostGIS** (PostgreSQL extension) for specialized geographic objects.
- Use **Redis** with `GEOADD` and `GEORADIUS` for high-speed, in-memory proximity searches.""",
        "difficulty": "Hard",
        "tags": [
          "Proximity Service",
          "Geohash",
          "PostGIS"
        ]
    },
    {
        "id": "system-design-12",
        "question": "How do you design a Ride-Hailing Service (like Uber)?",
        "answer": """**Ride-Hailing Service** matches riders with nearby drivers in real-time and tracks trip progress.

### Requirements
- Real-time location tracking of drivers.
- Fast matching of rider to driver.
- High availability and scalability.

### Architecture

```mermaid
graph LR
    R[Rider] <--> WS1[WebSocket Server]
    D[Driver] <--> WS2[WebSocket Server]
    WS1 --> MS[Matching Service]
    WS2 --> MS
    MS --> Loc[Location Service]
    Loc --> Redis[(Redis GEO)]
    style MS fill:#6366f1,color:#fff
    style Loc fill:#10b981,color:#fff
```

### Key Components
1. **Location Service**: Receives driver location updates every few seconds and stores them in Redis using `GEOADD`.
2. **Matching Service**: When a rider requests a trip, it queries Redis for nearby drivers and sends them requests.
3. **Trip DB**: Stores trip history and billing info.

### Optimization
- Use **Geohashing** to partition the map and distribute load across servers.
- Use **WebSockets** for real-time bidirectional communication for location updates and ride status.""",
        "difficulty": "Hard",
        "tags": [
          "Ride Hailing",
          "Real-time",
          "Geohash"
        ]
    },
    {
        "id": "system-design-13",
        "question": "How do you design a Trending Topics System (like Twitter Trends)?",
        "answer": """**Trending Topics System** identifies the most popular keywords or hashtags within a specific time window.

### Requirements
- Real-time or near real-time updates.
- Handle high volume of tweets.
- Accuracy and resistance to spam.

### Architecture

```mermaid
graph TD
    T[Tweet Stream] --> K[Kafka]
    K --> SS[Streaming System - Flink/Spark]
    SS --> C[Count-Min Sketch / Redis]
    SS --> DB[(Trends DB)]
    style SS fill:#f59e0b,color:#fff
    style C fill:#10b981,color:#fff
```

### Algorithms
- **Count-Min Sketch**: A probabilistic data structure that serves as a frequency table. It uses hash functions to map events to frequencies, saving memory at the cost of potential overestimation.
- **Sliding Window**: Count frequencies within the last hour, updated every minute.

### Spam Prevention
- Filter out common words (stop words).
- Rate limit updates from single users or IPs to prevent manipulation.""",
        "difficulty": "Hard",
        "tags": [
          "Trending Topics",
          "Streaming",
          "Count-Min Sketch"
        ]
    },
    {
        "id": "system-design-14",
        "question": "How do you design a Distributed File Storage System (like Dropbox)?",
        "answer": """**Distributed File Storage System** allows users to upload, download, and sync files across devices.

### Requirements
- Reliability (no data loss).
- Fast sync of large files.
- Conflict resolution.

### Architecture

```mermaid
graph TD
    C[Client] --> API[Storage API]
    API --> MD[(Metadata DB)]
    API --> OS[Object Storage - S3]
    C --> Notifier[Notification Service]
    Notifier --> C
    style OS fill:#10b981,color:#fff
    style MD fill:#6366f1,color:#fff
```

### Key Concepts
1. **Chunking**: Split large files into smaller chunks (e.g., 4MB). Only upload modified chunks to save bandwidth (Delta sync).
2. **Metadata DB**: Stores file names, sizes, chunk IDs, and user ownership. Cassandra or MySQL with sharding works well.
3. **Notification Service**: Uses long polling or WebSockets to notify clients about file changes on other devices.

### Conflict Resolution
- If two devices modify the same file simultaneously, keep both versions and notify the user to resolve manually.""",
        "difficulty": "Hard",
        "tags": [
          "File Storage",
          "Chunking",
          "S3"
        ]
    },
    {
        "id": "system-design-15",
        "question": "How do you design an Instagram-like Image Upload and Feed System?",
        "answer": """**Image Upload and Feed System** handles uploading images, generating thumbnails, and displaying them in a feed.

### Requirements
- Fast image upload and viewing.
- High availability.
- Scale to billions of images.

### Architecture

```mermaid
graph TD
    U[User] --> LB[Load Balancer]
    LB --> Upload[Upload Service] --> S3[Object Storage]
    Upload --> DB[(Metadata DB)]
    LB --> Feed[Feed Service] --> Cache[Feed Cache]
    style S3 fill:#10b981,color:#fff
    style Cache fill:#f59e0b,color:#fff
```

### Image Processing
- When an image is uploaded, an asynchronous worker generates multiple sizes (thumbnail, medium, large) and stores them in Object Storage (e.g., S3).
- Use a **CDN** to serve images to users with low latency.

### Feed Generation
- Similar to the News Feed system, use a hybrid push/pull model.
- Cache the user's feed (list of image IDs) in Redis for fast retrieval.""",
        "difficulty": "Medium",
        "tags": [
          "Image Upload",
          "CDN",
          "S3"
        ]
    },
    {
        "id": "system-design-16",
        "question": "How do you design an E-commerce Flash Sale System?",
        "answer": """**E-commerce Flash Sale System** handles a massive surge in traffic and orders for a limited time.

### Requirements
- Prevent overselling (strict inventory control).
- Handle massive concurrent requests.
- Low latency for order placement.

### Architecture

```mermaid
graph LR
    U[User] --> AG[API Gateway]
    AG --> C[Redis - Inventory]
    C -->|Success| Q[Order Queue]
    Q --> W[Order Workers] --> DB[(Order DB)]
    style C fill:#ff4444,color:#fff
    style Q fill:#f59e0b,color:#fff
```

### Key Strategies
1. **Redis Lua Scripts**: Decrement inventory atomically in Redis. If inventory reaches 0, reject further requests immediately at the cache layer.
2. **Asynchronous Order Processing**: Do not write to the database synchronously. Push successful requests to a message queue and let workers process them asynchronously.
3. **Rate Limiting**: Aggressively rate limit users to prevent bot attacks.

### DB Consistency
- The source of truth for inventory during the sale is Redis. Sync it back to the database after the sale or periodically.""",
        "difficulty": "Hard",
        "tags": [
          "Flash Sale",
          "Redis",
          "Queue"
        ]
    },
    {
        "id": "system-design-17",
        "question": "How do you design a Ticket Booking System (like Ticketmaster)?",
        "answer": """**Ticket Booking System** allows users to search for events and book seats. It must prevent double booking.

### Requirements
- No double booking of seats.
- Handle high traffic during on-sale times.
- Hold tickets temporarily while user completes payment.

### Architecture

```mermaid
graph TD
    U[User] --> BS[Booking Service]
    BS --> DB[(Relational DB)]
    BS --> C[Cache - Redis]
    style DB fill:#10b981,color:#fff
    style C fill:#f59e0b,color:#fff
```

### Double Booking Prevention
- Use **Relational Database** transactions with pessimistic or optimistic locking.
- **Pessimistic Locking**: `SELECT ... FOR UPDATE` locks the row until transaction completes.
- **Optimistic Locking**: Use a version number. Update fails if version changed since read.

### Ticket Hold
- When a user selects a seat, set its status to "Reserved" with a TTL (Time-to-Live) of 10 minutes in Redis or DB.
- If payment is not completed in time, release the seat.""",
        "difficulty": "Hard",
        "tags": [
          "Ticket Booking",
          "Transactions",
          "Locking"
        ]
    },
    {
        "id": "system-design-18",
        "question": "How do you design a Metrics & Alerting System (like Prometheus)?",
        "answer": """**Metrics & Alerting System** collects, stores, and analyzes time-series data from services and triggers alerts based on rules.

### Requirements
- Handle high write throughput.
- Efficient storage for time-series data.
- Real-time alerting.

### Architecture

```mermaid
graph LR
    S[Services] -->|Pull/Push| C[Collector]
    C --> TSDB[(Time-Series DB)]
    TSDB --> Q[Query Engine]
    Q --> A[Alert Manager] --> Notif[Email/Slack]
    style TSDB fill:#10b981,color:#fff
    style A fill:#ef4444,color:#fff
```

### Data Model
- **Time-Series Data**: `(timestamp, metric_name, labels, value)`.
- Example: `(1715280000, "http_requests_total", {method="GET", status="200"}, 45)`.

### Storage
- Use a specialized **Time-Series Database (TSDB)** like Prometheus, InfluxDB, or M3DB, optimized for sequential writes and time-range queries.

### Pull vs Push
- **Pull (Prometheus style)**: Collector scrapes metrics from targets. Easier to manage service discovery.
- **Push (StatsD style)**: Services send metrics to collector. Better for short-lived jobs.""",
        "difficulty": "Hard",
        "tags": [
          "Metrics",
          "TSDB",
          "Prometheus"
        ]
    },
    {
        "id": "system-design-19",
        "question": "How do you design a Log Aggregation System (like ELK)?",
        "answer": """**Log Aggregation System** collects logs from all servers and containers, indexes them, and makes them searchable.

### Requirements
- High ingestion rate.
- Full-text search capability.
- Scalable storage.

### Architecture

```mermaid
graph LR
    S[Servers] -->|Logs| F[Log Forwarder - Filebeat]
    F --> C[Log Collector - Logstash]
    C --> I[Search & Indexing - Elasticsearch]
    I --> V[Visualization - Kibana]
    style I fill:#6366f1,color:#fff
    style V fill:#10b981,color:#fff
```

### Key Components
1. **Forwarder**: Lightweight agent running on every server to ship logs.
2. **Collector**: Parses and transforms logs (e.g., extracting fields from JSON).
3. **Search & Indexing Engine**: Stores logs and builds inverted indexes for fast full-text search (e.g., Elasticsearch).

### Challenges
- **Volume**: Logs can grow extremely large. Use index rotation and move older logs to colder storage (S3) to save costs.""",
        "difficulty": "Hard",
        "tags": [
          "Log Aggregation",
          "Elasticsearch",
          "ELK"
        ]
    },
    {
        "id": "system-design-20",
        "question": "How do you design a Distributed Lock Manager?",
        "answer": """**Distributed Lock Manager** ensures that only one node in a distributed system can access a specific resource at a time.

### Requirements
- Mutual exclusion (only one holder).
- Deadlock free (locks must expire).
- Fault tolerance (survive node failures).

### Solutions
1. **Redis (Redlock algorithm)**: Uses multiple independent Redis instances to achieve consensus on lock acquisition.
2. **Zookeeper**: Uses ephemeral nodes. If the client disconnects, the node is deleted and the lock is released.
3. **Etcd**: Similar to Zookeeper, uses leases and keep-alive mechanisms.

### Implementation with Redis (Simple)
- To acquire: `SET resource_name my_random_value NX PX 30000` (Set if Not Exists, with 30s expiry).
- To release: Use a Lua script to check if the value matches before deleting, to prevent releasing another client's lock.

### Use Cases
- Preventing double processing of payments.
- Coordinating background cron jobs across instances.""",
        "difficulty": "Hard",
        "tags": [
          "Distributed Lock",
          "Redis",
          "Zookeeper"
        ]
    }
]

data.extend(new_questions)

with open(filepath, 'w') as f:
    json.dump(data, f, indent=2)

print(f"Appended {len(new_questions)} questions. Total: {len(data)}")
