import json

questions = [
    {
        "id": "cyber-76",
        "question": "What is Zero Trust Architecture (ZTA), and what are its core principles?",
        "answer": """### Zero Trust Architecture (ZTA)

Zero Trust is a security framework based on the principle of **'never trust, always verify.'** It assumes that threats exist both outside and inside the network, and therefore, no user or device should be trusted by default.

#### Core Principles of Zero Trust

1.  **Verify Explicitly:** Always authenticate and authorize based on all available data points, including user identity, location, device health, service or workload, data classification, and anomalies.
2.  **Use Least Privilege Access:** Limit user access with Just-In-Time and Just-Enough-Access (JIT/JEA), risk-based adaptive polices, and data protection to secure both data and productivity.
3.  **Assume Breach:** Minimize impact zones and segment access. Verify end-to-end encryption and use analytics to get visibility, drive detection, and improve defenses.

#### Mermaid Diagram: Zero Trust vs Traditional Perimeter Security

```mermaid
graph TD
    subgraph Traditional [Traditional Perimeter Security]
        P[Firewall/Perimeter] -->|Trusts| I[Internal Network]
        I --> U1[User 1]
        I --> U2[User 2]
        I --> S[Server]
        A[Attacker] -->|Breaches| P
        A -->|Free Movement| I
    end

    subgraph ZeroTrust [Zero Trust Architecture]
        U3[User/Device] -->|Request| B[Policy Enforcement Point]
        B -->|Checks| C[Policy Decision Point]
        C -->|Evaluate| ID[Identity Provider]
        C -->|Evaluate| D[Device Health]
        C -->|Evaluate| CT[Context/Risk]
        B -->|If Allowed| R[Micro-Segmented Resource]
    end
```

#### Key Components

*   **Micro-segmentation:** Breaking down security perimeters into small zones to maintain separate access for separate parts of the network.
*   **Multi-Factor Authentication (MFA):** Requiring more than one verification method.
*   **Identity and Access Management (IAM):** Controlling who has access to what.
*   **Endpoint Security:** Verifying the security posture of devices before granting access.
""",
        "difficulty": "Hard",
        "tags": ["Zero Trust", "Architecture", "Network Security", "IAM"]
    },
    {
        "id": "cyber-77",
        "question": "Explain Software Supply Chain Security and how to defend against attacks like SolarWinds or Log4j.",
        "answer": """### Software Supply Chain Security

Software Supply Chain Security involves securing all the components, libraries, tools, and processes involved in developing and delivering software. Attackers target the supply chain because compromising a single widely used component can grant access to thousands of downstream organizations.

#### Famous Examples

*   **SolarWinds (2020):** Attackers compromised the build system of SolarWinds' Orion software, inserting a backdoor into a legitimate update distributed to thousands of customers.
*   **Log4j (Log4Shell, 2021):** A critical vulnerability in a ubiquitous Java logging library allowed remote code execution, affecting countless applications globally.

#### Mermaid Diagram: Software Supply Chain Attack Vectors

```mermaid
graph TD
    D[Developer] -->|1. Compromised Code| S[Source Code Repository]
    S -->|2. Malicious Dependency| B[Build System]
    B -->|3. Compromised Build| R[Artifact Repository]
    R -->|4. Tampered Package| C[Customer/Production]
    
    subgraph Defenses
        S -.->|Code Review & Signing| S
        DP[Third-Party Deps] -.->|SCA Scanning| B
        B -.->|Hardened Build Environment| B
        R -.->|Artifact Signing/Provenance| R
    end
```

#### Defense Strategies

1.  **Software Bill of Materials (SBOM):** Maintain a comprehensive list of all components and dependencies used in your software.
2.  **Software Composition Analysis (SCA):** Automatically scan dependencies for known vulnerabilities and license issues.
3.  **Dependency Pinning and Hashing:** Lock dependencies to specific versions and verify their integrity using cryptographic hashes.
4.  **Vendor Risk Management:** Assess the security posture of third-party vendors and open-source projects.
5.  **Secure Build Pipelines:** Use isolated, ephemeral build environments and sign build artifacts to ensure provenance.
""",
        "difficulty": "Hard",
        "tags": ["Supply Chain", "SCA", "SBOM", "DevSecOps"]
    },
    {
        "id": "cyber-78",
        "question": "What is Cloud Security Posture Management (CSPM), and why is it important?",
        "answer": """### Cloud Security Posture Management (CSPM)

CSPM is a market segment of IT security tools that are designed to identify misconfiguration issues and compliance risks in the cloud. A central objective of CSPM is to continuously monitor cloud infrastructure for gaps in security policy enforcement.

#### Why CSPM is Important

In cloud environments, infrastructure is defined by code and can change rapidly. Manual audits are insufficient. Misconfigurations (like publicly accessible S3 buckets) are the leading cause of cloud data breaches.

#### Mermaid Diagram: CSPM Workflow

```mermaid
graph LR
    C[Cloud Providers<br>AWS, Azure, GCP] -->|API Integration| CSPM[CSPM Tool]
    CSPM -->|1. Discovery| D[Asset Inventory]
    CSPM -->|2. Assessment| A[Scan against Frameworks<br>CIS, NIST, HIPAA]
    CSPM -->|3. Detection| V[Identify Misconfigurations<br>& Vulnerabilities]
    V -->|4. Alerting| N[Notify Security Team]
    V -->|5. Remediation| R[Auto-Remediate<br>or Guidance]
```

#### Key Capabilities

*   **Continuous Monitoring:** Real-time visibility into cloud resources and their security state.
*   **Compliance Assessment:** Mapping cloud configurations to regulatory standards and best practices.
*   **Misconfiguration Remediation:** Automatically fixing or providing steps to fix security gaps.
*   **Risk Visualization:** Providing dashboards and reports to understand the overall security posture.
""",
        "difficulty": "Medium",
        "tags": ["Cloud Security", "CSPM", "Compliance", "AWS", "Azure"]
    },
    {
        "id": "cyber-79",
        "question": "Compare SAST, DAST, and IAST in DevSecOps.",
        "answer": """### SAST vs. DAST vs. IAST

These are three different methodologies for testing application security, often integrated into a DevSecOps CI/CD pipeline.

#### 1. SAST (Static Application Security Testing)
*   **Method:** Analyzes source code, bytecode, or binaries without executing the program.
*   **When:** Early in the SDLC (Static/White-box).
*   **Pros:** Finds issues early; points to the exact line of code; doesn't require a running app.
*   **Cons:** High false positives; cannot find runtime or configuration issues.

#### 2. DAST (Dynamic Application Security Testing)
*   **Method:** Attacks a running application from the outside to find security vulnerabilities.
*   **When:** Testing/Staging/Production (Dynamic/Black-box).
*   **Pros:** Finds runtime and environment issues; low false positives; language agnostic.
*   **Cons:** Finds issues late in SDLC; cannot pinpoint the exact code location.

#### 3. IAST (Interactive Application Security Testing)
*   **Method:** Combines elements of both SAST and DAST. It uses an agent inside the running application to monitor execution and analyze code.
*   **When:** During functional testing (Gray-box).
*   **Pros:** High accuracy (low false positives); provides code-level detail; finds runtime issues.
*   **Cons:** Can slow down application performance; requires language-specific agents.

#### Mermaid Diagram: Testing in the SDLC

```mermaid
graph LR
    Code[Code] -->|SAST| Build[Build]
    Build --> Test[Test/QA]
    Test -->|IAST| Deploy[Deploy]
    Deploy -->|DAST| Prod[Production]
    
    subgraph SDLC
        Code
        Build
        Test
        Deploy
        Prod
    end
```
""",
        "difficulty": "Medium",
        "tags": ["DevSecOps", "SAST", "DAST", "IAST", "Application Security"]
    },
    {
        "id": "cyber-80",
        "question": "How do you defend against and recover from a Ransomware attack?",
        "answer": """### Ransomware Defense and Recovery

Ransomware is malware that encrypts a victim's files, with the attacker demanding a ransom to restore access. Modern ransomware also involves data exfiltration (Double Extortion).

#### Defense-in-Depth Strategy

1.  **Preparation/Prevention:**
    *   **Backups:** Implement the 3-2-1 backup rule (3 copies, 2 different media, 1 offsite/immutable). This is the most critical recovery control.
    *   **Patch Management:** Keep systems updated to prevent exploitation of known vulnerabilities.
    *   **Endpoint Detection and Response (EDR):** Use advanced endpoint security to detect and block malicious behavior.
    *   **Email Security:** Filter malicious attachments and phishing links.
2.  **Containment:**
    *   **Network Segmentation:** Prevent lateral movement of the ransomware.
    *   **Privileged Access Management (PAM):** Restrict administrator credentials.

#### Mermaid Diagram: Ransomware Kill Chain and Defenses

```mermaid
graph TD
    Infection[1. Infection Vector<br>Phishing, RDP] -->|Defense: Email Filter, MFA| Execution[2. Malware Execution]
    Execution -->|Defense: EDR, Antivirus| C2[3. Command & Control]
    C2 -->|Defense: Network Monitoring| Discovery[4. Internal Recon]
    Discovery -->|Defense: Segmentation| Encryption[5. Data Encryption]
    Encryption -->|Defense: Immutable Backups| Ransom[6. Ransom Demand]
```

#### Recovery Process

1.  **Isolate:** Disconnect infected systems from the network immediately to stop the spread.
2.  **Identify:** Determine the strain of ransomware and the extent of the infection.
3.  **Contain:** Prevent further spread and secure unaffected systems.
4.  **Eradicate:** Remove the malware from infected systems.
5.  **Restore:** Restore data from clean, verified backups. Do not pay the ransom if possible, as it funds future attacks and does not guarantee data recovery.
""",
        "difficulty": "Medium",
        "tags": ["Ransomware", "Incident Response", "Backups", "EDR"]
    }
]

with open(r"c:\\projects\\roadmap\\scratch\\cybersecurity_batch_16.json", 'w', encoding='utf-8') as f:
    json.dump(questions, f, indent=2, ensure_ascii=False)

print("Successfully created c:\\projects\\roadmap\\scratch\\cybersecurity_batch_16.json")
