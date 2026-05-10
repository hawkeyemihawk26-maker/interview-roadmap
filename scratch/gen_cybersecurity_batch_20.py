import json

questions = [
    {
        "id": "cyber-96",
        "question": "How is Artificial Intelligence (AI) used in both offensive and defensive cybersecurity?",
        "answer": """### AI in Cybersecurity

Artificial Intelligence and Machine Learning (ML) are transforming cybersecurity, acting as both a powerful tool for defenders and a dangerous weapon for attackers.

#### 1. Defensive Use of AI
*   **Threat Detection:** AI can analyze vast amounts of data (logs, traffic) to identify patterns indicative of a cyberattack, often finding subtle anomalies that humans miss.
*   **Automated Response:** AI can automate responses to common threats, such as isolating a compromised host or blocking a malicious IP address (SOAR).
*   **Phishing Detection:** AI can analyze the content, tone, and sender behavior of emails to identify phishing attempts with high accuracy.
*   **Vulnerability Management:** AI can help prioritize vulnerabilities based on the likelihood of them being exploited.

#### 2. Offensive Use of AI (by Attackers)
*   **AI-Generated Phishing:** Attackers use LLMs (like ChatGPT) to generate highly convincing, grammatically correct phishing emails at scale, often tailored to specific individuals.
*   **Automated Vulnerability Discovery:** Attackers use AI to scan code and find zero-day vulnerabilities faster than human researchers.
*   **Polymorphic Malware:** AI can be used to mutate malware code dynamically, changing its signature to evade traditional antivirus detection while keeping its malicious function.
*   **Deepfakes:** Creating synthetic audio or video to impersonate executives for social engineering (vishing/CEO fraud).

#### Mermaid Diagram: AI in Cyber Conflict

```mermaid
graph TD
    subgraph Defenders [AI Defense]
        ML[Anomaly Detection] -->|Identifies| TA[Threat Actor]
        Auto[Automated Blocking] -->|Stops| Exp[Exploit]
    end
    subgraph Attackers [AI Offense]
        LLM[LLM/GenAI] -->|Generates| Phish[Convincing Phishing]
        Mut[Malware Mutation] -->|Evades| AV[Antivirus]
    end
    
    Phish -->|Targets| User[User]
    Exp -->|Targets| Sys[System]
```
""",
        "difficulty": "Medium",
        "tags": ["AI", "Machine Learning", "Phishing", "Threat Detection"]
    },
    {
        "id": "cyber-97",
        "question": "What are the primary security challenges of the Internet of Things (IoT)?",
        "answer": """### Internet of Things (IoT) Security

IoT devices (smart home devices, industrial sensors, medical equipment) are often connected to the internet but lack the security controls found in traditional computers.

#### Primary Challenges

1.  **Limited Resources:** Many IoT devices have low processing power and memory, making it impossible to run traditional security software or use strong encryption.
2.  **Hardcoded/Default Passwords:** Many devices ship with default passwords that are never changed, making them easy targets for brute-force attacks (e.g., the Mirai botnet).
3.  **Lack of Update Mechanisms:** Many devices cannot be easily updated to patch vulnerabilities, or vendors stop supporting them quickly.
4.  **Insecure Communication:** Data is often transmitted in cleartext or with weak encryption.
5.  **Physical Accessibility:** Devices placed in public or unmonitored areas can be physically tampered with.

#### Mermaid Diagram: IoT Attack Surface

```mermaid
graph TD
    User[User] -->|Control| App[Mobile App/Cloud]
    App -->|Command| Device[IoT Device]
    Device -->|Sensors| Physical[Physical World]
    
    Attacker((Attacker)) -->|1. Brute Force| Device
    Attacker -->|2. Intercept| App
    Attacker -->|3. Tamper| Physical
    
    Device -->|Compromised| Botnet[Botnet/DDoS]
```

#### Best Practices

*   **Change Default Passwords:** Mandate changing passwords during setup.
*   **Network Segmentation:** Put IoT devices on a separate VLAN, isolated from critical business systems.
*   **Disable Unused Services:** Turn off protocols like Telnet or UPnP if not needed.
*   **Regular Audits:** Monitor for unauthorized devices connecting to the network.
""",
        "difficulty": "Medium",
        "tags": ["IoT", "Network Security", "Botnet"]
    },
    {
        "id": "cyber-98",
        "question": "What is the OWASP API Security Top 10, and why is it separate from the web top 10?",
        "answer": """### OWASP API Security Top 10

As APIs (Application Programming Interfaces) became the backbone of modern web and mobile applications, OWASP realized that traditional web vulnerabilities didn't fully cover the unique risks associated with APIs. Thus, they created a specific list for APIs.

#### Why a Separate List?

Traditional web applications render HTML on the server. APIs, however, expose raw data directly (usually JSON or XML) and rely on the client (browser or app) to render it. This shifts the attack surface from page rendering to data manipulation and authorization.

#### Top 3 Vulnerabilities (from 2023 list)

1.  **API1:2023 Broken Object Level Authorization (BOLA):** Attackers exploit endpoints that do not check if the user is authorized to access the specific object requested (e.g., changing `/api/user/123` to `/api/user/124` and seeing another user's data).
2.  **API2:2023 Broken Authentication:** Poor implementation of authentication mechanisms, allowing attackers to compromise tokens or exploit implementation flaws.
3.  **API3:2023 Broken Object Property Level Authorization:** Exposing sensitive data properties that the user shouldn't see or allowing them to modify properties they shouldn't (e.g., changing a `role` property in a request).

#### Mermaid Diagram: BOLA Attack

```mermaid
sequenceDiagram
    participant Attacker
    participant API
    participant DB
    
    Attacker->>API: GET /api/account/123 (Valid Token)
    API->>DB: Fetch Account 123
    DB-->>API: Data
    API-->>Attacker: Account 123 Data
    
    Attacker->>API: GET /api/account/124 (Same Token)
    Note over API: Fails to check if Attacker owns Account 124
    API->>DB: Fetch Account 124
    DB-->>API: Data
    API-->>Attacker: Account 124 Data (Vulnerability!)
```

#### Defense Focus

API security relies heavily on **strict authorization checks** at the object level, proper authentication (JWT/OAuth), and rate limiting to prevent automated scraping.
""",
        "difficulty": "Hard",
        "tags": ["API Security", "OWASP", "BOLA", "Authorization"]
    },
    {
        "id": "cyber-99",
        "question": "What is BGP Hijacking, and how does it affect internet routing security?",
        "answer": """### BGP Hijacking

Border Gateway Protocol (BGP) is the routing protocol used to exchange routing information between autonomous systems (AS) on the internet. It is the postal system of the internet, deciding the best path for data to travel.

#### The Problem with BGP

BGP was designed without built-in security. It relies on trust. Routers assume that when an AS announces it owns a certain range of IP addresses (a prefix), it is telling the truth.

#### What is BGP Hijacking?

BGP Hijacking occurs when an attacker (or a misconfigured router) maliciously announces ownership of IP prefixes that it does not actually control. This causes traffic intended for the legitimate owner to be routed to the attacker instead.

#### Mermaid Diagram: BGP Hijacking

```mermaid
graph TD
    User[User] -->|Traffic| GoodISP[Legitimate ISP]
    GoodISP -->|Routes to| RealServer[Target Website]
    
    BadISP[Attacker ISP] -->|False BGP Announcement| GoodISP
    GoodISP -->|Misrouted Traffic| BadISP
    BadISP -->|Sniffs/Drops| Attacker[Attacker Server]
    
    style BadISP fill:#f9f,stroke:#333,stroke-width:2px
```

#### Consequences

*   **Data Interception:** Attackers can sniff traffic, including credentials and sensitive data, before forwarding it to the real destination (Man-in-the-Middle).
*   **Denial of Service (DoS):** Traffic is routed to a black hole and dropped.
*   **Spam/Phishing:** Using hijacked IP space to send spam or host phishing sites with a good reputation.

#### Defenses

*   **RPKI (Resource Public Key Infrastructure):** A cryptographic method for binding a resource holder's IP address block to their public key. Routers can use RPKI to verify if a BGP announcement is authorized.
""",
        "difficulty": "Hard",
        "tags": ["BGP", "Network Security", "Routing", "RPKI"]
    },
    {
        "id": "cyber-100",
        "question": "What are the common security vulnerabilities in Blockchain and Smart Contracts?",
        "answer": """### Blockchain & Smart Contract Security

While blockchain technology is inherently secure against tampering due to its cryptographic nature and consensus mechanisms, the applications built on top of it (like smart contracts) are often vulnerable.

#### Common Smart Contract Vulnerabilities (Ethereum/Solidity)

1.  **Reentrancy:** A vulnerability where a function makes an external call to an untrusted contract before it resolves its own state. The untrusted contract can call back into the original function recursively, draining funds.
2.  **Integer Overflow/Underflow:** (In older Solidity versions) When an arithmetic operation exceeds the storage size, causing numbers to wrap around.
3.  **Front-Running (MEV):** Since transactions are visible in the mempool before being mined, an attacker can broadcast a transaction with a higher gas price to get their transaction processed first, profiting from the state change.

#### Mermaid Diagram: Reentrancy Attack

```mermaid
sequenceDiagram
    participant VictimContract
    participant AttackerContract
    
    AttackerContract->>VictimContract: withdraw()
    VictimContract->>AttackerContract: send funds
    Note over AttackerContract: fallback() function triggers
    AttackerContract->>VictimContract: withdraw() again!
    Note over VictimContract: State not updated yet!
    VictimContract->>AttackerContract: send funds again
```

#### Defenses

*   **Audits:** Professional security audits of smart contract code before deployment are mandatory due to the immutable nature of blockchain.
*   **Checks-Effects-Interactions Pattern:** Always update the contract state (e.g., balance) *before* making external calls.
*   **Use Established Libraries:** Use libraries like OpenZeppelin which provide audited implementations of common patterns.
""",
        "difficulty": "Hard",
        "tags": ["Blockchain", "Smart Contract", "Reentrancy", "Solidity"]
    }
]

with open(r"c:\\projects\\roadmap\\scratch\\cybersecurity_batch_20.json", 'w', encoding='utf-8') as f:
    json.dump(questions, f, indent=2, ensure_ascii=False)

print("Successfully created c:\\projects\\roadmap\\scratch\\cybersecurity_batch_20.json")
