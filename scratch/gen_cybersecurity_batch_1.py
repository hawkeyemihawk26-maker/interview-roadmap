import json

questions = [
    {
        "id": "cybersecurity-1",
        "question": "What is Threat Modeling, and how do you use the STRIDE methodology to identify security threats?",
        "tags": ["Cybersecurity", "Threat Modeling"],
        "answer": """**Threat Modeling** is a structured approach to identifying, quantifying, and addressing security risks in a system. It involves understanding the system's architecture, identifying potential threats, and implementing countermeasures.

### The STRIDE Methodology
STRIDE is a mnemonic developed by Microsoft for categorizing security threats:

| Threat | Security Property | Description | Example |
|---|---|---|---|
| **S**poofing | Authenticity | Pretending to be someone or something else. | Using stolen credentials. |
| **T**ampering | Integrity | Modifying data or code. | Modifying a database record. |
| **R**epudiation | Non-repudiability | Claiming not to have performed an action. | Denying a transaction occurred. |
| **I**nformation Disclosure | Confidentiality | Exposing data to unauthorized users. | Reading a private file. |
| **D**enial of Service | Availability | Making a system unavailable. | Flooding a server with traffic. |
| **E**levation of Privilege | Authorization | Gaining unauthorized access levels. | Becoming an admin from a guest account. |

### Threat Modeling Process

```mermaid
graph TD
    A[Identify Assets] --> B[Diagram System Architecture]
    B --> C[Apply STRIDE to Components]
    C --> D[Identify Potential Threats]
    D --> E[Develop Mitigation Strategies]
    E --> F[Validate Mitigations]
    
    style A fill:#60a5fa,color:#fff
    style B fill:#60a5fa,color:#fff
    style C fill:#f87171,color:#fff
    style D fill:#f87171,color:#fff
    style E fill:#34d399,color:#fff
    style F fill:#34d399,color:#fff
```

### Practical Tip
Pro Tip: Use automated threat modeling tools like OWASP Threat Dragon or Microsoft Threat Modeling Tool to speed up the process and maintain consistency."""
    },
    {
        "id": "cybersecurity-2",
        "question": "Explain SQL Injection (SQLi) and how to prevent it in modern applications.",
        "tags": ["Cybersecurity", "Web Security"],
        "answer": """**SQL Injection (SQLi)** is a vulnerability where an attacker manipulates a database query by injecting malicious SQL code through user input. This can allow the attacker to view, modify, or delete sensitive data.

### How it Works
When an application concatenates user input directly into a SQL query string without sanitization, the input is interpreted as code.

### Attack Vector Diagram

```mermaid
sequenceDiagram
    participant Attacker
    participant App as Application
    participant DB as Database
    
    Attacker->>App: Input: ' OR '1'='1
    App->>DB: Query: SELECT * FROM users WHERE user = '' OR '1'='1'
    DB-->>App: Returns all user records (True condition)
    App-->>Attacker: Displays sensitive data
```

### Prevention Strategies
1. **Parameterized Queries (Prepared Statements)**: This is the most effective defense. It treats input as data, not executable code.
2. **Object-Relational Mapping (ORM)**: Using ORMs like Hibernate or Entity Framework often prevents SQLi by default.
3. **Input Validation**: Allow-list valid input and reject everything else.

### Practical Tip
Pro Tip: Always use parameterized queries even for internal or non-user-facing database interactions to maintain a defense-in-depth posture."""
    },
    {
        "id": "cybersecurity-3",
        "question": "Describe how to integrate security into a CI/CD pipeline (DevSecOps).",
        "tags": ["DevSecOps", "CI/CD"],
        "answer": """**DevSecOps** is the practice of integrating security checks at every stage of the software development lifecycle, particularly within the automated CI/CD pipeline. This shifts security "left" (earlier in the process).

### Key Security Gates in CI/CD

| Stage | Tool Type | Description |
|---|---|---|
| **Code** | Pre-commit hooks | Checks for hardcoded secrets before code is committed. |
| **Build** | SAST (Static Application Security Testing) | Analyzes source code for vulnerabilities without running it. |
| **Package** | SCA (Software Composition Analysis) | Checks open-source dependencies for known vulnerabilities. |
| **Deploy** | DAST (Dynamic Application Security Testing) | Tests the running application for vulnerabilities from the outside. |

### DevSecOps Pipeline Diagram

```mermaid
graph LR
    Dev[Developer] -->|Commit| Git[Git Repo]
    Git -->|Trigger| CI[CI/CD Pipeline]
    
    subgraph CI Pipeline
        Build[Build] --> SAST[SAST Scan]
        SAST --> SCA[Dependency Scan]
        SCA --> Test[Unit/Integration Tests]
        Test --> Deploy[Deploy to Staging]
        Deploy --> DAST[DAST Scan]
    end
    
    DAST -->|Pass| Prod[Deploy to Production]
    
    style CI fill:#f8fafc
    style SAST fill:#f87171,color:#fff
    style SCA fill:#f87171,color:#fff
    style DAST fill:#f87171,color:#fff
    style Prod fill:#34d399,color:#fff
```

### Practical Tip
Pro Tip: Automate the breaking of the build if a critical vulnerability is found by SAST or SCA tools to prevent insecure code from moving forward."""
    },
    {
        "id": "cybersecurity-4",
        "question": "What is Zero Trust Architecture, and what are its core principles?",
        "tags": ["Cybersecurity", "Architecture"],
        "answer": """**Zero Trust** is a security model based on the principle of "never trust, always verify." It assumes that threats can exist both outside and inside the network, and therefore, no user or device should be trusted by default.

### Core Principles
1. **Verify Explicitly**: Always authenticate and authorize based on all available data points (user identity, location, device health, service, etc.).
2. **Use Least Privilege Access**: Limit user access with Just-In-Time (JIT) and Just-Enough-Access (JEA) policies.
3. **Assume Breach**: Minimize blast radius by segmenting networks and using end-to-end encryption.

### Zero Trust vs Traditional Model

```mermaid
graph TD
    subgraph Traditional Perimeter Model
        Ext[External Network] -->|Firewall| Int[Trusted Internal Network]
        Int --> App1[App]
        Int --> App2[App]
    end
    
    subgraph Zero Trust Model
        User[User/Device] -->|Continuous Verification| Proxy[Access Proxy]
        Proxy -->|Micro-segmentation| App3[App 1]
        Proxy -->|Micro-segmentation| App4[App 2]
    end
    
    style Int fill:#bbf7d0
    style Proxy fill:#fecaca
```

### Practical Tip
Pro Tip: Implement micro-segmentation in your cloud environments to ensure that if one service is compromised, the attacker cannot easily move laterally to other services."""
    },
    {
        "id": "cybersecurity-5",
        "question": "Compare OAuth 2.0 and OpenID Connect (OIDC). When should you use which?",
        "tags": ["Cybersecurity", "Authentication", "Authorization"],
        "answer": """While often used together, **OAuth 2.0** and **OpenID Connect (OIDC)** serve different purposes. OAuth 2.0 is for **authorization**, while OIDC is for **authentication**.

### Key Differences

| Feature | OAuth 2.0 | OpenID Connect (OIDC) |
|---|---|---|
| **Primary Purpose** | Authorization (Access delegation) | Authentication (Identity verification) |
| **Analogy** | Hotel Key Card (Access to room) | Passport (Proof of identity) |
| **Token Type** | Access Token (opaque or JWT) | ID Token (Always JWT) |
| **Information** | Grants access to resources | Provides user profile information |

### OIDC Flow Diagram (Abstract)

```mermaid
sequenceDiagram
    participant User
    participant App as Client App
    participant OP as OpenID Provider (e.g., Google)
    
    User->>App: Clicks "Login with Google"
    App->>OP: Redirects to OP with request
    User->>OP: Authenticates (Username/Password)
    OP->>App: Returns ID Token and Access Token
    App->>App: Validates ID Token to verify identity
    App-->>User: Logged in successfully
```

### Practical Tip
Pro Tip: Always use OpenID Connect (OIDC) when you need to authenticate a user and know who they are, and use OAuth 2.0 when you need to authorize an application to access resources on behalf of a user."""
    }
]

with open(r'c:\projects\roadmap\scratch\cybersecurity_batch_1.json', 'w', encoding='utf-8') as f:
    json.dump(questions, f, indent=2, ensure_ascii=False)

print("Successfully created cybersecurity_batch_1.json")
