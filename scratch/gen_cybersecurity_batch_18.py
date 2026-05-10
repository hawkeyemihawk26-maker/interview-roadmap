import json

questions = [
    {
        "id": "cyber-86",
        "question": "What are the common types of Phishing attacks, and how do they differ?",
        "answer": """### Types of Phishing Attacks

Phishing is a form of social engineering where attackers deceive users into revealing sensitive information or installing malware. While the core concept is the same, the execution methods vary.

#### Common Types

1.  **Phishing (Bulk):** Mass emails sent to a large number of people, hoping a small percentage will fall for the scam (e.g., fake invoice or login alert).
2.  **Spear Phishing:** Highly targeted attacks aimed at a specific individual or organization. Attackers use personal or professional information to make the email seem legitimate.
3.  **Whaling:** A type of spear phishing targeting high-profile executives (CEOs, CFOs). The goal is often to steal large sums of money or highly sensitive corporate data.
4.  **Vishing (Voice Phishing):** Phishing conducted over the phone. Attackers often impersonate bank officials or technical support.
5.  **Smishing (SMS Phishing):** Phishing conducted via text messages.

#### Mermaid Diagram: Phishing Attack Taxonomy

```mermaid
graph TD
    P[Social Engineering] --> Ph[Phishing]
    Ph --> Bulk[Bulk Phishing<br>Wide net, generic]
    Ph --> Spear[Spear Phishing<br>Targeted, personalized]
    Spear --> Whaling[Whaling<br>Targeting Execs]
    Ph --> Channel[By Channel]
    Channel --> Email[Email]
    Channel --> Vishing[Vishing<br>Voice/Phone]
    Channel --> Smishing[Smishing<br>SMS/Text]
```

#### Defenses

*   **Security Awareness Training:** Educating users on how to spot phishing indicators.
*   **Email Authentication:** Implementing SPF, DKIM, and DMARC.
*   **Multi-Factor Authentication (MFA):** Preventing access even if credentials are stolen.
*   **Endpoint Security:** Detecting and blocking malicious links and attachments.
""",
        "difficulty": "Easy",
        "tags": ["Phishing", "Social Engineering", "Email Security"]
    },
    {
        "id": "cyber-87",
        "question": "Explain common cybersecurity compliance frameworks like GDPR, HIPAA, and PCI-DSS.",
        "answer": """### Cybersecurity Compliance Frameworks

Compliance frameworks provide a structured set of guidelines and best practices for organizations to manage risk and protect data.

#### Common Frameworks

1.  **GDPR (General Data Protection Regulation):**
    *   **Scope:** European Union citizens' data, regardless of where the organization is located.
    *   **Focus:** Privacy, consent, right to be forgotten, and data breach notification.
    *   **Penalties:** Can be extremely high (up to 4% of annual global turnover).

2.  **HIPAA (Health Insurance Portability and Accountability Act):**
    *   **Scope:** US healthcare organizations and their business associates.
    *   **Focus:** Protecting Protected Health Information (PHI).
    *   **Key Rules:** Privacy Rule, Security Rule, and Breach Notification Rule.

3.  **PCI-DSS (Payment Card Industry Data Security Standard):**
    *   **Scope:** Any organization that accepts, processes, stores, or transmits credit card information.
    *   **Focus:** Securing cardholder data.
    *   **Requirements:** Maintaining a secure network, protecting cardholder data, maintaining a vulnerability management program, etc.

#### Mermaid Diagram: Compliance Overlap

```mermaid
graph TD
    subgraph GDPR [GDPR - EU Privacy]
        A[Consent]
        B[Breach Notification]
        C[Data Minimization]
    end
    subgraph HIPAA [HIPAA - US Healthcare]
        D[PHI Protection]
        B2[Breach Notification]
        E[Access Controls]
    end
    subgraph PCIDSS [PCI-DSS - Payments]
        F[Card Data Security]
        E2[Access Controls]
        G[Network Security]
    end
    
    style B fill:#f9f,stroke:#333,stroke-width:2px
    style B2 fill:#f9f,stroke:#333,stroke-width:2px
    style E fill:#ccf,stroke:#333,stroke-width:2px
    style E2 fill:#ccf,stroke:#333,stroke-width:2px
```

#### Importance of Compliance

Compliance is often required by law or contract. It helps organizations build trust with customers, avoid fines, and improve their overall security posture.
""",
        "difficulty": "Medium",
        "tags": ["Compliance", "GDPR", "HIPAA", "PCI-DSS", "Privacy"]
    },
    {
        "id": "cyber-88",
        "question": "What is a Zero-Day Vulnerability, and how are they handled?",
        "answer": """### Zero-Day Vulnerability

A Zero-Day vulnerability is a software flaw that is unknown to the vendor or those responsible for patching it. It's called "Zero-Day" because the vendor has had zero days to fix it once it's discovered by the public or exploited in the wild.

#### The Lifecycle of a Zero-Day

1.  **Creation:** A flaw is introduced during software development.
2.  **Discovery:** An attacker or researcher finds the flaw before the vendor does.
3.  **Exploitation:** Attackers create an exploit to take advantage of the flaw.
4.  **Discovery by Vendor:** The vendor becomes aware of the flaw (often due to it being used in attacks).
5.  **Patching:** The vendor develops and releases a patch.
6.  **Application:** Users apply the patch (no longer a zero-day).

#### Mermaid Diagram: Zero-Day Timeline

```mermaid
timeline
    title Zero-Day Vulnerability Timeline
    Vulnerability Introduced : Flaw created in code
    Discovered by Attacker : Vulnerability found secretly
    Exploit in the Wild : Attacks occur using the flaw
    Vendor Discovered : Vendor learns of the flaw
    Patch Released : Vendor fixes the flaw
    System Patched : User applies the fix
```

#### Handling Zero-Days

*   **For Vendors:** Rapid response teams, incident handling, and developing patches quickly.
*   **For Organizations:**
    *   **Defense-in-Depth:** Having layers of security (like network segmentation or EDR) that can block attacks even if a zero-day is used.
    *   **Threat Intelligence:** Monitoring for indicators of compromise (IOCs) related to zero-day attacks.
    *   **Virtual Patching:** Using WAFs or IPS rules to block the exploit traffic before a software patch is available.
""",
        "difficulty": "Hard",
        "tags": ["Zero-Day", "Vulnerability", "Patch Management", "Exploit"]
    },
    {
        "id": "cyber-89",
        "question": "What is Identity Governance and Administration (IGA)?",
        "answer": """### Identity Governance and Administration (IGA)

IGA is a policy-based approach to IAM that helps organizations manage user access across systems. It combines Identity Governance (segregation of duties, role management, logging, analytics) with Identity Administration (account provisioning, password management).

#### Core Functions

1.  **Access Certification:** Periodic review of user access rights by managers to ensure they are still appropriate.
2.  **Provisioning/Deprovisioning:** Automatically creating or removing user accounts based on HR triggers (e.g., new hire or termination).
3.  **Role-Based Access Control (RBAC):** Assigning permissions based on job roles rather than individual users.
4.  **Separation of Duties (SoD):** Ensuring that no single person has enough access to execute a malicious act without collusion (e.g., the person who requests a purchase cannot also approve it).

#### Mermaid Diagram: IGA Lifecycle

```mermaid
graph TD
    HR[HR System] -->|New Hire| IGA[IGA System]
    IGA -->|Provision| App1[Application 1]
    IGA -->|Provision| App2[Application 2]
    
    Mgr[Manager] -->|Access Review| IGA
    IGA -->|Revoke Excess| App2
    
    HR -->|Termination| IGA
    IGA -->|Deprovision| App1
    IGA -->|Deprovision| App2
```

#### Benefits of IGA

*   **Compliance:** Providing audit trails to prove compliance with regulations.
*   **Security:** Reducing the risk of insider threats and orphaned accounts (active accounts for former employees).
*   **Efficiency:** Automating manual access request processes.
""",
        "difficulty": "Hard",
        "tags": ["IAM", "IGA", "Compliance", "Access Control"]
    },
    {
        "id": "cyber-90",
        "question": "What is a Bug Bounty Program, and what is Responsible Disclosure?",
        "answer": """### Bug Bounty Programs & Responsible Disclosure

These are mechanisms for organizations to harness the skills of the global security research community to find vulnerabilities in their systems.

#### Bug Bounty Program

A program where an organization pays ethical hackers (security researchers) a reward (bounty) for finding and reporting valid security vulnerabilities in their systems.
*   **Platforms:** Bugcrowd, HackerOne, or self-hosted programs.
*   **Benefits:** Diverse testing, cost-effective (pay for results), and identifies flaws before malicious attackers do.

#### Responsible Disclosure (Coordinated Disclosure)

A process where security researchers agree to report vulnerabilities directly to the affected organization first, giving them a reasonable amount of time to fix the flaw before making it public.

#### Mermaid Diagram: Responsible Disclosure Process

```mermaid
sequenceDiagram
    participant Researcher
    participant Vendor
    participant Public
    
    Researcher->>Vendor: 1. Discovers & Reports Vulnerability (Private)
    Vendor->>Vendor: 2. Verifies & Fixes Vulnerability
    Vendor->>Researcher: 3. Confirms Fix & Rewards (Optional)
    Vendor->>Public: 4. Releases Patch & Advisory
    Researcher->>Public: 5. Publishes Write-up (Optional)
```

#### Why it Matters

Irresponsible disclosure (publishing a vulnerability before a patch exists) puts users at risk because attackers can immediately exploit the flaw. Responsible disclosure ensures that users are protected by a patch when they learn about the vulnerability.
""",
        "difficulty": "Easy",
        "tags": ["Bug Bounty", "Vulnerability Disclosure", "Ethical Hacking"]
    }
]

with open(r"c:\\projects\\roadmap\\scratch\\cybersecurity_batch_18.json", 'w', encoding='utf-8') as f:
    json.dump(questions, f, indent=2, ensure_ascii=False)

print("Successfully created c:\\projects\\roadmap\\scratch\\cybersecurity_batch_18.json")
