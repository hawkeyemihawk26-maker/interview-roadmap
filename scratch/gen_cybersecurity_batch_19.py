import json

questions = [
    {
        "id": "cyber-91",
        "question": "What are Advanced Persistent Threats (APTs), and what are their characteristics?",
        "answer": """### Advanced Persistent Threats (APTs)

An APT is a stealthy threat actor, typically a nation-state or state-sponsored group, which gains unauthorized access to a computer network and remains undetected for an extended period.

#### Characteristics of APTs

1.  **Advanced:** Attackers have significant resources, sophisticated tools, and deep expertise. They often use zero-day exploits and custom malware.
2.  **Persistent:** The goal is not to cause immediate damage but to maintain long-term access to steal data or spy on the target.
3.  **Threat:** They are active, organized human adversaries, not just automated malware.

#### Mermaid Diagram: APT Lifecycle

```mermaid
graph TD
    1[Initial Compromise] -->|Spear Phishing, Vulnerabilities| 2[Establish Foothold]
    2 -->|Install Backdoors| 3[Privilege Escalation]
    3 -->|Acquire Admin Credentials| 4[Internal Reconnaissance]
    4 -->|Map Network & Find Assets| 5[Lateral Movement]
    5 -->|Move to Target Systems| 6[Maintain Presence]
    6 -->|Stay Hidden| 7[Data Exfiltration]
    7 -->|Steal Data| 6
```

#### Common APT Tactics

*   **Living off the Land (LotL):** Using legitimate system tools (like PowerShell or WMI) to carry out attacks, making them harder to detect.
*   **Custom Malware:** Developing malware specifically for the target organization.
*   **Slow and Low:** Operating slowly and generating minimal noise to avoid triggering security alerts.
""",
        "difficulty": "Hard",
        "tags": ["APT", "Threat Actor", "Cyber Espionage"]
    },
    {
        "id": "cyber-92",
        "question": "Explain Container Security and best practices for Docker and Kubernetes.",
        "answer": """### Container Security

Container security involves protecting the entire container ecosystem, including the container images, runtime environment, orchestrator (like Kubernetes), and the underlying host OS.

#### Key Risk Areas

1.  **Image Vulnerabilities:** Using base images with known vulnerabilities.
2.  **Container Escape:** An attacker breaking out of a container to access the host system.
3.  **Insecure Orchestrator Configuration:** Leaving Kubernetes APIs exposed or using weak access controls.

#### Mermaid Diagram: Container Security Stack

```mermaid
graph TD
    subgraph Host [Host Layer]
        HOS[Hardened Host OS]
    end
    subgraph Runtime [Container Runtime Layer]
        CR[Docker / containerd]
        C1[Container 1]
        C2[Container 2]
    end
    subgraph Orchestration [Orchestrator Layer]
        K8s[Kubernetes API Server]
    end
    
    HOS --> CR
    CR --> C1
    CR --> C2
    K8s --> CR
    
    style HOS fill:#f9f,stroke:#333,stroke-width:2px
    style K8s fill:#ccf,stroke:#333,stroke-width:2px
```

#### Best Practices

*   **Scan Images:** Use tools like Trivy or Clair to scan container images for vulnerabilities before deployment.
*   **Use Minimal Base Images:** Use images like Alpine or Distroless to reduce the attack surface.
*   **Least Privilege:** Run containers as non-root users whenever possible.
*   **Network Policies:** Use Kubernetes Network Policies to restrict traffic between containers.
*   **Secrets Management:** Don't bake secrets into images; use Kubernetes Secrets or external vaults.
""",
        "difficulty": "Hard",
        "tags": ["Container Security", "Docker", "Kubernetes", "DevSecOps"]
    },
    {
        "id": "cyber-93",
        "question": "What are the security challenges unique to Serverless Architecture?",
        "answer": """### Serverless Security

Serverless computing (e.g., AWS Lambda, Azure Functions) abstracts the infrastructure away from the developer. While this removes the need to patch servers, it introduces new security challenges.

#### Unique Challenges

1.  **Increased Attack Surface:** An application may consist of hundreds of small functions, each triggered by different events (APIs, storage uploads, database changes), increasing the surface area to secure.
2.  **Insecure Direct Object References (IDOR) at Scale:** Functions often have direct access to resources, making authorization checks critical.
3.  **Over-privileged IAM Roles:** Developers often give functions more permissions than they need (e.g., giving a function full S3 access when it only needs to read one bucket).
4.  **Short-Lived (Ephemeral) Nature:** Traditional security agents (like EDR) cannot be installed on serverless environments because the infrastructure is managed by the cloud provider.

#### Mermaid Diagram: Serverless Event-Driven Attack

```mermaid
graph LR
    Attacker[Attacker] -->|1. Malicious Upload| S3[Storage Bucket]
    S3 -->|2. Triggers| Func[Serverless Function]
    Func -->|3. Over-privileged Access| DB[(Database)]
    Func -->|4. Exfiltrates Data| Attacker
```

#### Best Practices

*   **Function-Level IAM:** Apply the principle of least privilege to each individual function.
*   **API Gateways:** Use API Gateways to handle authentication and rate limiting before traffic reaches functions.
*   **Code Security:** Focus heavily on secure coding practices, as the application code is the primary defense.
""",
        "difficulty": "Hard",
        "tags": ["Serverless", "Cloud Security", "IAM", "AWS Lambda"]
    },
    {
        "id": "cyber-94",
        "question": "What is Quantum Cryptography and Post-Quantum Cryptography (PQC)?",
        "answer": """### Quantum Cryptography vs. PQC

The development of quantum computers poses a significant threat to modern cryptography. Algorithms like RSA and ECC, which protect most internet traffic today, can be easily broken by a sufficiently powerful quantum computer using Shor's algorithm.

#### 1. Quantum Cryptography (Quantum Key Distribution - QKD)
*   **What it is:** Using the laws of quantum mechanics to perform cryptographic tasks.
*   **Example:** Quantum Key Distribution (QKD) allows two parties to produce a shared random secret key known only to them, which can then be used to encrypt and decrypt messages.
*   **Key Feature:** If an eavesdropper attempts to intercept the key generation, the quantum state changes, immediately alerting the parties.

#### 2. Post-Quantum Cryptography (PQC)
*   **What it is:** Classical cryptographic algorithms (running on standard computers) that are believed to be secure against attacks by quantum computers.
*   **Why we need it:** We need secure communication *before* everyone has quantum computers, and QKD requires specialized hardware.
*   **Examples:** Lattice-based cryptography, hash-based signatures.

#### Mermaid Diagram: The Quantum Threat

```mermaid
graph TD
    subgraph Classical World
        RSA[RSA Encryption]
        ECC[ECC Encryption]
        Data[Secure Data]
    end
    subgraph Quantum Threat
        QC[Quantum Computer]
        Shor[Shor's Algorithm]
    end
    
    QC --> Shor
    Shor -->|Breaks| RSA
    Shor -->|Breaks| ECC
    
    subgraph Solutions
        PQC[Post-Quantum Cryptography]
        QKD[Quantum Key Distribution]
    end
    
    PQC -->|Protects| Data
    QKD -->|Protects| Data
```

#### Status

NIST is currently standardizing PQC algorithms. Organizations are encouraged to begin assessing their "quantum readiness" by identifying where they use vulnerable algorithms.
""",
        "difficulty": "Hard",
        "tags": ["Cryptography", "Quantum", "PQC", "QKD"]
    },
    {
        "id": "cyber-95",
        "question": "How does Tor (Onion Routing) work, and what are its security implications?",
        "answer": """### Tor (The Onion Router)

Tor is a free and open-source software for enabling anonymous communication. It directs Internet traffic through a free, worldwide, volunteer overlay network consisting of more than seven thousand relays to conceal a user's location and usage from anyone conducting network surveillance or traffic analysis.

#### How it Works: Onion Routing

Onion routing refers to the method of wrapping messages in layers of encryption (like layers of an onion).
1.  The client selects a path of three nodes (Entry, Middle, Exit).
2.  The client encrypts the data once for each node.
3.  Each node removes its layer of encryption to find out where to send the data next.
4.  No single node knows the full path from the source to the destination.

#### Mermaid Diagram: Tor Circuit

```mermaid
graph LR
    User[User/Client] -->|Layer 3 Encrypted| Entry[Entry Node]
    Entry -->|Layer 2 Encrypted| Middle[Middle Node]
    Middle -->|Layer 1 Encrypted| Exit[Exit Node]
    Exit -->|Unencrypted| Dest[Destination Website]
    
    style Entry fill:#f9f,stroke:#333,stroke-width:2px
    style Exit fill:#ccf,stroke:#333,stroke-width:2px
```

#### Security Implications

*   **Anonymity:** Protects user privacy against surveillance.
*   **Censorship Circumvention:** Allows users to access blocked content.
*   **Malicious Use:** Used by cybercriminals to host dark web marketplaces (Onion services) or for Command and Control (C2) servers.
*   **Exit Node Risk:** The exit node can see the unencrypted traffic if the destination doesn't use HTTPS. Exit nodes can be run by malicious actors to sniff data.
""",
        "difficulty": "Hard",
        "tags": ["Tor", "Anonymity", "Privacy", "Network Security"]
    }
]

with open(r"c:\\projects\\roadmap\\scratch\\cybersecurity_batch_19.json", 'w', encoding='utf-8') as f:
    json.dump(questions, f, indent=2, ensure_ascii=False)

print("Successfully created c:\\projects\\roadmap\\scratch\\cybersecurity_batch_19.json")
