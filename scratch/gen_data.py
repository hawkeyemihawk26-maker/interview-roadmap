import json

domains = [
    {
        "id": "1",
        "name": "AI/ML Engineering",
        "slug": "ai-ml",
        "icon": "Brain",
        "description": "Master Agentic Workflows, RAG, and Large Action Models in the era of Bedrock Nova.",
        "foundation": {
            "title": "Core Foundations",
            "items": ["Transformers Architecture", "Prompt Engineering 2.0", "Vector Databases", "Embeddings & Tokenization"]
        },
        "advanced": {
            "title": "2026 Specializations",
            "items": ["Agentic Orchestration (LangGraph/CrewAI)", "Bedrock Nova Integration", "Multi-modal RAG", "LLM Fine-tuning & Distillation"]
        },
        "questions": [
            {"q": "What is Agentic RAG and how does it differ from standard RAG?", "a": "Agentic RAG uses autonomous agents to iteratively reason about queries, retrieve multi-step context, and validate answers, whereas standard RAG is a single-shot retrieve-and-generate process.", "d": "Medium", "t": ["RAG", "Agents"]},
            {"q": "Explain the significance of AWS Bedrock Nova in 2026.", "a": "Bedrock Nova provides high-speed, multi-modal reasoning capabilities with native support for tool-use and long-context windows (2M+ tokens), enabling complex agentic workflows.", "d": "Hard", "t": ["AWS", "LLM"]},
            # ... I will generate 20 in the final script
        ]
    },
    {
        "id": "2",
        "name": "Frontend Engineering",
        "slug": "frontend",
        "icon": "Layout",
        "description": "Next.js 16, React Compiler, and the future of Component-Driven UI.",
        "foundation": {
            "title": "Modern Core",
            "items": ["TypeScript 5.x", "Tailwind CSS v4", "React 19/20 Fundamentals", "Next.js App Router"]
        },
        "advanced": {
            "title": "High Performance",
            "items": ["React Compiler Optimization", "Server Components & Server Actions", "Partial Prerendering (PPR)", "WebAssembly in Frontend"]
        },
        "questions": [
            {"q": "How does the React Compiler (React Forget) change manual memoization?", "a": "The React Compiler automatically handles useMemo, useCallback, and React.memo optimizations at compile-time, removing the need for manual dependency tracking.", "d": "Medium", "t": ["React", "Performance"]},
            {"q": "What is the primary benefit of Tailwind CSS v4's engine?", "a": "Tailwind v4 features a zero-runtime, lightning-fast Rust-based engine that simplifies configuration and enables deep-integration with CSS-in-JS patterns.", "d": "Easy", "t": ["CSS", "Tailwind"]}
        ]
    },
    {
        "id": "3",
        "name": "Backend Engineering",
        "slug": "backend",
        "icon": "Server",
        "description": "Scalable Systems with Rust, Axum, and Event-Driven Architecture.",
        "foundation": {
            "title": "System Design",
            "items": ["REST vs gRPC vs GraphQL", "Database Indexing & Sharding", "Caching Strategies (Redis/Memcached)", "OAuth2 & JWT"]
        },
        "advanced": {
            "title": "Modern Backend",
            "items": ["Rust Backend with Axum", "Distributed Systems Observability", "Event Sourcing & CQRS", "Kubernetes Operator Pattern"]
        },
        "questions": [
            {"q": "Why is Rust becoming the standard for backend services in 2026?", "a": "Rust offers memory safety without a garbage collector, high concurrency through Send/Sync traits, and exceptional performance compared to Node.js or Go.", "d": "Medium", "t": ["Rust", "Backend"]},
            {"q": "Explain the difference between horizontal and vertical sharding.", "a": "Horizontal sharding splits rows across multiple databases, while vertical sharding splits columns/tables into different database instances.", "d": "Medium", "t": ["Database", "Architecture"]}
        ]
    },
    {
        "id": "4",
        "name": "AWS & Cloud Platform",
        "slug": "aws-cloud",
        "icon": "Cloud",
        "description": "Cloud-Native architecture, IaC, and Serverless optimization.",
        "foundation": {
            "title": "Cloud Essentials",
            "items": ["VPC Networking", "IAM Policies & Roles", "S3 Storage Classes", "EC2 vs Fargate"]
        },
        "advanced": {
            "title": "Platform Engineering",
            "items": ["AWS CDK v3 & OpenTofu", "Serverless Containers with Lambda/Rust", "AWS Bedrock Nova Security", "FinOps & Cost Optimization"]
        },
        "questions": [
            {"q": "What is the 'Cold Start' problem in Lambda and how do you mitigate it?", "a": "Cold starts occur when a new execution environment is initialized. Mitigation includes Provisioned Concurrency, using Rust/Go for faster init, or SnapStart.", "d": "Medium", "t": ["AWS", "Serverless"]},
            {"q": "Compare AWS CDK with Terraform in a 2026 context.", "a": "AWS CDK allows using general-purpose languages (TS/Python), while Terraform (or OpenTofu) uses HCL. CDK excels in AWS integration, Terraform in multi-cloud.", "d": "Easy", "t": ["IaC", "AWS"]}
        ]
    },
    {
        "id": "5",
        "name": "MAANG Interview Prep",
        "slug": "maang",
        "icon": "Code2",
        "description": "Cracking the code at Google, Meta, and beyond with advanced DSA.",
        "foundation": {
            "title": "Algorithms & DSA",
            "items": ["Sliding Window & Two Pointers", "Dynamic Programming Mastery", "Graph Theory (DFS/BFS)", "Trie & Segment Trees"]
        },
        "advanced": {
            "title": "Top-Tier Interviewing",
            "items": ["System Design for Billions", "Object Oriented Design (OOD)", "Behavioral (STAR Method)", "Low-Level Design (LLD)"]
        },
        "questions": [
            {"q": "How do you optimize a system that receives 1 million writes per second?", "a": "Use a write-ahead log (WAL), message queues (Kafka) for buffering, and NoSQL databases with LSM trees (like Cassandra/ScyllaDB).", "d": "Hard", "t": ["System Design", "Scalability"]},
            {"q": "What is the time complexity of searching in a Balanced Binary Search Tree?", "a": "O(log N), as the height of the tree is guaranteed to be logarithmic relative to the number of nodes.", "d": "Easy", "t": ["DSA", "Complexity"]}
        ]
    }
]

# Expanding to 20 questions per domain (mocking for now, will fill with real 2026 data)
final_data = []
for d in domains:
    vault = []
    base_questions = d.pop("questions")
    for i in range(20):
        if i < len(base_questions):
            q = base_questions[i]
        else:
            q = {"q": f"Sample 2026 {d['name']} Question {i+1}", "a": "Highly detailed answer about modern tech.", "d": "Medium", "t": ["2026", d['slug']]}
        
        vault.append({
            "id": f"{d['slug']}-{i+1}",
            "question": q["q"],
            "answer": q["a"],
            "difficulty": q.get("d", "Medium"),
            "tags": q.get("t", ["General"])
        })
    d["interviewVault"] = vault
    final_data.append(d)

with open('c:/projects/roadmap/src/data/roadmap-data.json', 'w') as f:
    json.dump(final_data, f, indent=2)
