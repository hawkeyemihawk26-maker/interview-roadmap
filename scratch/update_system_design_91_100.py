import json

filepath = 'c:/projects/roadmap/scratch/system_design_100.json'

with open(filepath, 'r') as f:
    data = json.load(f)

# Create a map for easy lookup
data_map = {item['id']: item for item in data}

# Question 91
if 'system-design-91' in data_map:
    data_map['system-design-91']['answer'] = """**Data Warehousing** is the process of collecting, storing, and managing data from varied sources to provide meaningful business insights. It is optimized for **OLAP (Online Analytical Processing)**.

### Key Concepts
- **OLTP vs OLAP**: OLTP is for day-to-day transactions (fast, small writes). OLAP is for analysis (complex, large reads).
- **Star Schema**: A central fact table connected to multiple dimension tables.
- **Snowflake Schema**: An extension of star schema where dimension tables are normalized.

### Architecture

```mermaid
graph LR
    DB[(OLTP DBs)] -->|ETL| DW[Data Warehouse]
    Logs[(App Logs)] -->|ETL| DW
    SaaS[(SaaS Data)] -->|ETL| DW
    DW --> BI[BI Tools / Analytics]
    style DW fill:#f59e0b,color:#fff
```

### Use Case
- Generating monthly sales reports.
- Analyzing user behavior trends over years."""

# Question 92
if 'system-design-92' in data_map:
    data_map['system-design-92']['answer'] = """**ETL** stands for **Extract, Transform, and Load**. It is a process used to move data from multiple sources to a data warehouse.

### The 3 Phases
1. **Extract**: Read data from source systems (DBs, APIs, Logs).
2. **Transform**: Clean, filter, aggregate, and normalize data. (e.g., converting currency, removing duplicates).
3. **Load**: Write the transformed data into the target database (Data Warehouse).

### Flow

```mermaid
graph TD
    A[Sources: MySQL, Logs, S3] -->|Extract| B(Staging Area)
    B -->|Transform| C(Cleaned & Aggregated Data)
    C -->|Load| D[(Data Warehouse)]
    style B fill:#6366f1,color:#fff
    style C fill:#10b981,color:#fff
```

### Modern Alternative: ELT
With powerful modern data warehouses (like Snowflake or BigQuery), data is loaded first and transformed inside the warehouse."""

# Question 93
if 'system-design-93' in data_map:
    data_map['system-design-93']['answer'] = """Both are Big Data frameworks but they differ in processing speed and architecture.

### 1. Apache Hadoop (MapReduce)
A framework that allows for the distributed processing of large data sets across clusters of computers.
- **Storage**: HDFS (Hadoop Distributed File System).
- **Processing**: MapReduce (Disk-based).
- **Pros**: Cost-effective for massive datasets, very reliable.
- **Cons**: Slow (writes intermediate states to disk).

### 2. Apache Spark
A unified analytics engine for large-scale data processing.
- **Processing**: In-Memory processing.
- **Speed**: Up to 100x faster than Hadoop MapReduce.
- **Pros**: Fast, supports streaming, machine learning, and SQL.
- **Cons**: High memory consumption.

### Comparison

```mermaid
graph TD
    subgraph Hadoop
    H_In[Input] --> H_Map[Map] --> H_Disk[(Disk)] --> H_Reduce[Reduce] --> H_Out[Output]
    end
    subgraph Spark
    S_In[Input] --> S_Mem[In-Memory RDD Operations] --> S_Out[Output]
    end
    style S_Mem fill:#10b981,color:#fff
    style H_Disk fill:#ef4444,color:#fff
```"""

# Question 94
if 'system-design-94' in data_map:
    data_map['system-design-94']['answer'] = """**MapReduce** is a programming model and an associated implementation for processing and generating big data sets with a parallel, distributed algorithm on a cluster.

### Phases
1. **Map**: Filters and sorts data (e.g., grouping words by key).
2. **Shuffle & Sort**: Orchestrates data movement between map and reduce tasks.
3. **Reduce**: Aggregates data (e.g., summing counts).

### Visualizing Word Count

```mermaid
graph TD
    Input[Deer, Bear, River, Car, Car, River] --> Map
    Map -->|Key-Value| Intermediate[Deer:1, Bear:1, River:2, Car:2]
    Intermediate --> Reduce
    Reduce --> Output[Total Counts]
```"""

# Question 95
if 'system-design-95' in data_map:
    data_map['system-design-95']['answer'] = """A **Time Series Database (TSDB)** is optimized for handling time series data, which are sequences of data points indexed in time order.

### Why use a TSDB?
- **High Write Throughput**: Optimized for continuous streams of inserts.
- **Time-based Queries**: Fast queries over time ranges (e.g., "CPU usage in the last 5 mins").
- **Data Retention**: Automatic deletion of old data.
- **Downsampling**: Aggregating old data to save space.

### Architecture

```mermaid
graph LR
    M[Metrics/IoT] -->|Stream| TSDB[(TSDB)]
    TSDB -->|Query| D[Grafana/Dashboards]
    style TSDB fill:#06b6d4,color:#fff
```

### Examples
- Prometheus (Metrics).
- InfluxDB.
- TimescaleDB (PostgreSQL extension)."""

# Question 96
if 'system-design-96' in data_map:
    data_map['system-design-96']['answer'] = """A **Graph Database** uses graph structures for semantic queries with nodes, edges, and properties to represent and store data.

### Concepts
- **Nodes**: Entities (e.g., People, Products).
- **Edges**: Relationships (e.g., "Follows", "Bought").
- **Properties**: Information about nodes/edges.

### Visual

```mermaid
graph TD
    Alice((Alice)) -->|FRIEND| Bob((Bob))
    Alice -->|BOUGHT| P1[Laptop]
    Bob -->|LIKES| P1
    style Alice fill:#ec4899,color:#fff
    style Bob fill:#a855f7,color:#fff
```

### Use Cases
- Social Networks.
- Fraud Detection.
- Recommendation Engines (e.g., "People you may know").
- Knowledge Graphs."""

# Question 97
if 'system-design-97' in data_map:
    data_map['system-design-97']['answer'] = """**Spatial Data** represents information about the physical location and shape of geometric objects. **Spatial Indexing** is used to query this data efficiently.

### Spatial Indexing Techniques
1. **Geohash**: Divides the world into a grid. Each cell is represented by a base32 string. Longer strings = smaller areas.
2. **Quadtree**: A tree data structure in which each internal node has exactly four children. Used to recursively subdivide space.
3. **R-Tree**: Groups nearby objects and represents them with their minimum bounding rectangle in the next higher level of the tree.

### Quadtree Visual

```mermaid
graph TD
    Root[World] --> Q1[NE]
    Root --> Q2[NW]
    Root --> Q3[SE]
    Root --> Q4[SW]
    Q1 --> Q1_1[City A]
    style Root fill:#64748b,color:#fff
```

### Use Cases
- Finding nearby drivers in Uber.
- Finding restaurants in Google Maps."""

# Question 98
if 'system-design-98' in data_map:
    data_map['system-design-98']['answer'] = """**Full-Text Search** refers to techniques for searching a single computer-stored document or a collection in a full-text database. It is much faster than SQL `LIKE %query%`.

### How it Works: The Inverted Index
Instead of searching document by document for a word, it creates a map of words to the documents they appear in.

### Visual

```mermaid
graph LR
    subgraph Inverted Index
    T1[Apple] --> D1[Doc 1, Doc 3]
    T2[Banana] --> D2[Doc 2, Doc 3]
    end
    style T1 fill:#ef4444,color:#fff
    style T2 fill:#eab308,color:#fff
```

### Tech Stack
- Elasticsearch.
- Apache Solr.
- Meilisearch."""

# Question 99
if 'system-design-99' in data_map:
    data_map['system-design-99']['answer'] = """**Fuzzy Search** or approximate string matching is the technique of finding strings that match a pattern approximately (rather than exactly).

### Core Concepts
- **Levenshtein Distance**: The number of single-character edits (insertions, deletions, or substitutions) required to change one word into another.
- **N-Grams**: Breaking a word into smaller chunks of size $N$. E.g., "apple" with 2-grams: `ap, pp, pl, le`.

### Use Case
- Auto-correcting user typos in search bars (e.g., searching for "appl" still finds "apple").

### Visual (Levenshtein)
```text
kitten -> sitten (substitution)
sitten -> sittin (substitution)
sittin -> sitting (insertion)
Distance = 3
```"""

# Question 100
if 'system-design-100' in data_map:
    data_map['system-design-100']['answer'] = """Designing a system like **Google Maps** requires handling massive amounts of spatial data, routing algorithms, and high-throughput read requests.

### Core Components
1. **Spatial Indexing**: Using **Quadtree** or **Geohash** to find nearby points of interest (POIs) or drivers.
2. **Routing Service**: Using algorithms like **Dijkstra** or **A*** on a graph of road segments to find the shortest/fastest path.
3. **Tile Server**: Serving map images (tiles) based on zoom level and coordinates.
4. **Data Aggregator**: Collecting real-time traffic data from active users.

### High-Level Architecture

```mermaid
graph TD
    Client[User App] --> LB[Load Balancer]
    LB --> TS[Tile Server]
    LB --> RS[Routing Service]
    LB --> POI[POI Service]
    
    RS --> RD[(Road Graph DB)]
    POI --> SD[(Spatial DB/Quadtree)]
    
    TS --> CDN[CDN]
    style LB fill:#6366f1,color:#fff
```

### Challenges
- **Real-time traffic**: Processing streams of location data to update ETAs.
- **Graph size**: The world road network is massive; must be partitioned geographically."""

# Write back to file
with open(filepath, 'w') as f:
    json.dump(data, f, indent=2)

print("Updated questions 91-100 with detailed answers and diagrams.")
