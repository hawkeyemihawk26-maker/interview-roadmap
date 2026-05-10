import json

questions = [
    {
        "id": "cyber-81",
        "question": "What is a Buffer Overflow, and how do modern operating systems defend against it?",
        "answer": """### Buffer Overflow

A Buffer Overflow occurs when a program writes more data to a buffer than it can hold, causing the excess data to overflow into adjacent memory. This can corrupt data, crash the program, or, most dangerously, allow an attacker to execute arbitrary code (Remote Code Execution).

#### How it Works

In C/C++, which lack automatic bounds checking, a function might read input into a fixed-size stack buffer without checking the size. An attacker can provide input that fills the buffer and overwrites the **Return Address** on the stack, pointing it to malicious code (shellcode) they injected.

#### Mermaid Diagram: Stack Buffer Overflow

```mermaid
graph TD
    subgraph Normal Stack
        B[Buffer Space] --> R[Return Address] --> S[Saved Frame Pointer]
    end
    subgraph Overflowed Stack
        A[Attacker Data] -->|Fills| B2[Buffer Space]
        A -->|Overwrites| R2[Malicious Return Address]
        R2 -->|Points to| SC[Shellcode in Buffer]
    end
```

#### OS Defenses

1.  **ASLR (Address Space Layout Randomization):** Randomizes the memory locations of the stack, heap, and libraries every time the program runs. This makes it hard for attackers to predict target addresses.
2.  **DEP (Data Execution Prevention) / NX (No-Execute):** Marks certain areas of memory (like the stack) as non-executable. If the CPU tries to execute code in these areas, the program crashes.
3.  **Stack Canaries:** Small, random values placed on the stack before the return address. The system checks if the canary is intact before returning from a function. If it's overwritten (by an overflow), the system terminates the program.
""",
        "difficulty": "Hard",
        "tags": ["Buffer Overflow", "Memory Safety", "ASLR", "DEP", "C/C++"]
    },
    {
        "id": "cyber-82",
        "question": "Explain Side-Channel Attacks with examples like Spectre and Meltdown.",
        "answer": """### Side-Channel Attacks

A Side-Channel Attack is any attack based on information gained from the physical implementation of a computer system, rather than weaknesses in the implemented algorithm itself. Examples include timing information, power consumption, or electromagnetic leaks.

#### Spectre and Meltdown (Hardware Vulnerabilities)

These are critical vulnerabilities discovered in 2018 that affect almost all modern processors. They exploit **Speculative Execution**, a performance optimization where the CPU guesses which instructions will be executed next and processes them in advance.

*   **Meltdown:** Breaks the isolation between user applications and the operating system. It allows a malicious program to access the memory of other programs and the OS.
*   **Spectre:** Breaks the isolation between different applications. It allows an attacker to trick a program into revealing its secrets by exploiting speculative execution.

#### Mermaid Diagram: Speculative Execution & Spectre

```mermaid
sequenceDiagram
    participant CPU
    participant Cache
    participant Attacker
    
    CPU->>CPU: 1. Branch Prediction (Guessing)
    CPU->>CPU: 2. Speculative Execution (Accessing secret memory)
    CPU->>Cache: 3. Leaves trace in Cache (Microarchitectural state)
    CPU->>CPU: 4. Guess was wrong! Revert state.
    Attacker->>Cache: 5. Side-Channel: Measure access time to infer secret
```

#### Mitigation

Mitigating these attacks often requires software patches (which can degrade performance) or hardware microcode updates. Modern CPUs are being designed with hardware-level fixes to prevent speculative execution leaks.
""",
        "difficulty": "Hard",
        "tags": ["Side-Channel", "Spectre", "Meltdown", "Hardware Security"]
    },
    {
        "id": "cyber-83",
        "question": "What are Honeypots and Deception Technology in cybersecurity?",
        "answer": """### Honeypots and Deception Technology

A **Honeypot** is a controlled, isolated security resource (decoy) designed to be probed, attacked, or compromised. It has no production value, so any activity interacting with it is likely malicious.

#### Purposes of Honeypots

1.  **Early Warning:** Detect attacks before they reach production systems.
2.  **Intelligence Gathering:** Study attacker techniques, tools, and motives.
3.  **Diversion:** Waste attacker time and resources on a decoy.

#### Deception Technology

Deception technology takes honeypots a step further by automating the deployment and management of thousands of decoys (files, credentials, networks, Active Directory objects) across the enterprise.

#### Mermaid Diagram: Honeypot in a Network

```mermaid
graph TD
    Internet((Internet)) --> Firewall[Firewall]
    Firewall --> DMZ[DMZ]
    DMZ --> Web[Web Server]
    DMZ --> HP[Honeypot]
    Firewall --> Internal[Internal Network]
    
    Attacker((Attacker)) -->|Probes| Internet
    Attacker -->|Attacks| HP
    HP -->|Alerts| SIEM[Security Team / SIEM]
```

#### Types of Honeypots

*   **Low-Interaction:** Emulate only certain services (e.g., a fake SSH port). Easy to deploy but less realistic.
*   **High-Interaction:** Real operating systems and applications. Harder to maintain and riskier if compromised, but gather more detailed intelligence.
""",
        "difficulty": "Medium",
        "tags": ["Honeypot", "Deception", "Threat Detection", "Network Security"]
    },
    {
        "id": "cyber-84",
        "question": "Compare SIEM and SOAR in security operations.",
        "answer": """### SIEM vs. SOAR

Both SIEM and SOAR are critical tools in a modern Security Operations Center (SOC), but they serve different primary purposes.

#### 1. SIEM (Security Information and Event Management)
*   **Primary Function:** Data aggregation and correlation.
*   **How it works:** Collects logs and event data from across the enterprise (servers, firewalls, endpoints), correlates them, and generates alerts for suspicious activity.
*   **Key Value:** Visibility and compliance.

#### 2. SOAR (Security Orchestration, Automation, and Response)
*   **Primary Function:** Automation and workflow management.
*   **How it works:** Takes alerts from SIEM or other tools and automates the response using **Playbooks** (e.g., automatically blocking an IP or isolating a machine).
*   **Key Value:** Efficiency and speed (reducing MTTR).

#### Mermaid Diagram: SIEM and SOAR Integration

```mermaid
graph TD
    Logs[Logs & Events] --> SIEM[SIEM]
    SIEM -->|Correlates & Generates| Alert[Alert]
    Alert --> SOAR[SOAR]
    SOAR -->|Orchestrates| Action[Automated Actions]
    Action -->|Block IP| Firewall[Firewall]
    Action -->|Isolate Host| EDR[EDR]
    Action -->|Open Ticket| ITSM[Jira/ServiceNow]
```

#### Summary of Differences

| Feature | SIEM | SOAR |
| :--- | :--- | :--- |
| **Focus** | Detection & Visibility | Automation & Response |
| **Input** | Raw Logs & Events | Alerts from SIEM/Security tools |
| **Output** | Alerts for analysts | Automated actions & playbooks |
""",
        "difficulty": "Medium",
        "tags": ["SIEM", "SOAR", "SOC", "Automation"]
    },
    {
        "id": "cyber-85",
        "question": "What are the common Penetration Testing Methodologies?",
        "answer": """### Penetration Testing Methodologies

A penetration test (pentest) is a simulated cyberattack against your computer system to check for exploitable vulnerabilities. To ensure thoroughness and consistency, testers follow established methodologies.

#### Common Methodologies

1.  **OWASP (Open Web Application Security Project):** The gold standard for web application security. The OWASP Top 10 lists the most critical web application vulnerabilities.
2.  **OSSTMM (Open Source Security Testing Methodology Manual):** A peer-reviewed methodology for security testing, covering operational security, trust, and metrics.
3.  **PTES (Penetration Testing Execution Standard):** Defines a standard for penetration testing, covering 7 phases from pre-engagement to reporting.
4.  **NIST SP 800-115:** Technical guide to information security testing and assessment by the US National Institute of Standards and Technology.

#### Mermaid Diagram: PTES Penetration Testing Phases

```mermaid
graph TD
    1[Pre-engagement Interactions] --> 2[Intelligence Gathering]
    2 --> 3[Threat Modeling]
    3 --> 4[Vulnerability Analysis]
    4 --> 5[Exploitation]
    5 --> 6[Post Exploitation]
    6 --> 7[Reporting]
```

#### Key Phases Explained

*   **Intelligence Gathering:** Reconnaissance to gather information about the target (OSINT, scanning).
*   **Vulnerability Analysis:** Identifying flaws that could be exploited.
*   **Exploitation:** Safely attempting to compromise systems based on identified vulnerabilities.
*   **Post Exploitation:** Determining the value of the compromised machine and maintaining control for further analysis.
""",
        "difficulty": "Medium",
        "tags": ["Penetration Testing", "Methodology", "OWASP", "PTES"]
    }
]

with open(r"c:\\projects\\roadmap\\scratch\\cybersecurity_batch_17.json", 'w', encoding='utf-8') as f:
    json.dump(questions, f, indent=2, ensure_ascii=False)

print("Successfully created c:\\projects\\roadmap\\scratch\\cybersecurity_batch_17.json")
