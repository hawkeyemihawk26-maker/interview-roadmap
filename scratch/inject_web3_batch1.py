import json

file_path = r'c:\projects\roadmap\src\data\roadmap-data.json'

with open(file_path, 'r', encoding='utf8') as f:
    data = json.load(f)

new_questions = [
    {
        "id": "web3-1",
        "title": "What is a blockchain, and how does it maintain its structure?",
        "difficulty": "EASY",
        "tags": ["#FUNDAMENTALS", "#BLOCKCHAIN"],
        "answer": "A blockchain is a distributed, immutable ledger that records transactions across a network of computers. It is called a \"blockchain\" because it consists of a series of blocks linked together in a chronological chain. Each block contains a list of transactions, a timestamp, and a cryptographic hash of the previous block.\n\nThe structure is maintained through this cryptographic linking. Every block (except the genesis block) references the hash of the block before it. If someone attempts to alter a transaction in a past block, the hash of that block will change. This change breaks the link with all subsequent blocks, making the tampering immediately detectable by the network. To make a valid change, an attacker would have to recalculate all subsequent hashes and convince the majority of the network that their chain is the valid one, which is computationally infeasible in a large network.",
        "diagram": "graph LR\n    subgraph \"Block 1 (Genesis)\"\n        B1[Data]\n        H1[Hash: 0000a]\n    end\n    subgraph \"Block 2\"\n        B2[Data]\n        P2[Prev Hash: 0000a]\n        H2[Hash: 0000b]\n    end\n    subgraph \"Block 3\"\n        B3[Data]\n        P3[Prev Hash: 0000b]\n        H3[Hash: 0000c]\n    end\n    B1 --> B2\n    H1 -.-> P2\n    B2 --> B3\n    H2 -.-> P3"
    },
    {
        "id": "web3-2",
        "title": "How do cryptographic hash functions ensure block integrity?",
        "difficulty": "EASY",
        "tags": ["#CRYPTOGRAPHY", "#SECURITY"],
        "answer": "Cryptographic hash functions are mathematical algorithms that take an input of any size and produce a fixed-size string of characters, usually a 256-bit hash (like SHA-256). They are crucial for blockchain integrity due to several key properties.\n\nFirst, they are **deterministic**, meaning the same input always produces the exact same output. Second, they are **one-way**; it is computationally impossible to revert the hash back to the original data. Third, they exhibit the **avalanche effect**, where a tiny change in the input (like changing a single letter) results in a completely different hash. In a blockchain, the hash of a block is calculated based on its contents, including the transactions and the previous block's hash. This ensures that any tampering with the data immediately changes the block's hash, alerting the network to the discrepancy.",
        "diagram": "graph TD\n    I1[\"Input: 'Hello World'\"] --> F1[SHA-256 Hash Function]\n    F1 --> O1[\"Output: b94d27b9934d3d08a52e52d7da7dabfac484efe37a5380ee9088f7ace2efcde9\"]\n    I2[\"Input: 'Hello world'\"] --> F2[SHA-256 Hash Function]\n    F2 --> O2[\"Output: 64ec88ca00b268e5ba1a35678a1b5316d212f4f366b2477232534a8aeca37f3c\"]\n    style O1 fill:#0f172a,stroke:#38bdf8\n    style O2 fill:#0f172a,stroke:#f43f5e"
    },
    {
        "id": "web3-3",
        "title": "What is the role of a genesis block in a blockchain?",
        "difficulty": "EASY",
        "tags": ["#FUNDAMENTALS", "#BLOCKCHAIN"],
        "answer": "The genesis block is the first block of a blockchain network. It is unique because it is the only block that does not reference a previous block's hash, as there is no history before it. It is usually hardcoded into the software of the blockchain protocol.\n\nThe role of the genesis block is to serve as the foundation of the entire chain. It establishes the initial state, sometimes distributing the initial supply of tokens or setting initial parameters. Because all subsequent blocks are cryptographically linked back to the genesis block, any client syncing with the network can verify the entire history of transactions starting from this trusted starting point. In Bitcoin, the genesis block (Block 0) was mined by Satoshi Nakamoto and contained a message referencing a newspaper headline about bank bailouts, serving as a timestamp and a statement of intent.",
        "diagram": "graph LR\n    subgraph \"Genesis Block (Index 0)\"\n        H0[Hash: 0000abc]\n        P0[Prev Hash: 0000000]\n        D0[Data: Initial State]\n    end\n    subgraph \"Block 1 (Index 1)\"\n        H1[Hash: 0000def]\n        P1[Prev Hash: 0000abc]\n        D1[Data: Transactions]\n    end\n    subgraph \"Block 2 (Index 2)\"\n        H2[Hash: 0000ghi]\n        P2[Prev Hash: 0000def]\n        D2[Data: Transactions]\n    end\n    H0 -.-> P1\n    H1 -.-> P2"
    },
    {
        "id": "web3-4",
        "title": "How does a peer-to-peer (P2P) network work in a blockchain?",
        "difficulty": "MEDIUM",
        "tags": ["#NETWORKING", "#P2P"],
        "answer": "A blockchain operates on a peer-to-peer (P2P) network architecture, where all participants (nodes) have equal privileges and responsibilities. There is no central server or authority controlling the flow of information. Instead, nodes connect directly to each other to share data.\n\nWhen a user initiates a transaction, it is broadcast to their connected peers. These peers validate the transaction and relay it to their own peers, a process known as a **gossip protocol**. This ensures that the transaction spreads rapidly across the entire network. Similarly, when a miner or validator successfully creates a new block, it is broadcast to the network. Each node independently verifies the new block's validity (checking signatures, transaction validity, and consensus rules) before adding it to their local copy of the ledger and propagating it further. This decentralized structure makes the network highly resilient to censorship and single points of failure.",
        "diagram": "graph TD\n    subgraph \"P2P Mesh Network\"\n        N1((Node A)) --- N2((Node B))\n        N1 --- N3((Node C))\n        N2 --- N3\n        N2 --- N4((Node D))\n        N3 --- N5((Node E))\n        N4 --- N5\n    end\n    Tx[New Transaction] --> N1\n    N1 -->|Broadcast| N2\n    N1 -->|Broadcast| N3\n    N2 -->|Relay| N4\n    N3 -->|Relay| N5\n    style Tx fill:#22c55e,stroke:#fff"
    },
    {
        "id": "web3-5",
        "title": "What is the difference between Public, Private, and Consortium blockchains?",
        "difficulty": "MEDIUM",
        "tags": ["#ARCHITECTURE", "#BLOCKCHAIN"],
        "answer": "Blockchains can be categorized based on who is allowed to participate in the network and access the data.\n\n**Public Blockchains** (e.g., Bitcoin, Ethereum) are permissionless. Anyone can join the network, read the data, submit transactions, and participate in the consensus process. They are highly decentralized and secure but can be slower and more expensive due to the overhead of global consensus.\n\n**Private Blockchains** are permissioned and controlled by a single organization. Only authorized participants can join and access the data. They are highly centralized but offer high throughput and privacy, making them suitable for internal enterprise use cases.\n\n**Consortium Blockchains** (or Federated blockchains) are a hybrid approach controlled by a group of organizations (e.g., a group of banks). They are more decentralized than private chains but more controlled than public ones. Consensus is driven by a pre-selected set of nodes, offering a balance between trust, speed, and privacy.",
        "diagram": "graph TD\n    subgraph \"Public (Permissionless)\"\n        P1[Anyone can Read/Write/Validate]\n        P2[Slow, High Cost, High Security]\n    end\n    subgraph \"Private (Permissioned)\"\n        Pr1[Single Entity Controls Access]\n        Pr2[Fast, Low Cost, Low Security]\n    end\n    subgraph \"Consortium (Hybrid)\"\n        C1[Group of Entities Control Access]\n        C2[Moderate Speed & Security]\n    end\n    style P1 fill:#0f172a,stroke:#38bdf8\n    style Pr1 fill:#0f172a,stroke:#f43f5e\n    style C1 fill:#0f172a,stroke:#a855f7"
    },
    {
        "id": "web3-6",
        "title": "How is immutability achieved in a blockchain?",
        "difficulty": "MEDIUM",
        "tags": ["#FUNDAMENTALS", "#SECURITY"],
        "answer": "Immutability—the inability to change data once recorded—is a core feature of blockchain. It is achieved through a combination of cryptography, chaining, and network consensus.\n\nAs discussed, blocks are linked via cryptographic hashes. If data in block N is changed, its hash changes. Since block N+1 stores the hash of block N, block N+1 now points to an invalid hash. To fix this, the attacker must recalculate the hash for block N, update block N+1 with the new hash, and then recalculate the hash for block N+1. This process must be repeated for all subsequent blocks up to the current tip of the chain.\n\nIn a Proof-of-Work system, this recalculation requires solving a complex mathematical puzzle for each block, which takes immense computational power. Furthermore, the attacker must do this faster than the rest of the network is adding new blocks to maintain the longest chain. Unless the attacker controls more than 50% of the network's computing power (a 51% attack), they cannot rewrite history, making the data practically immutable.",
        "diagram": "graph LR\n    subgraph \"Original Chain\"\n        B1[Block 1] --> B2[Block 2]\n        B2 --> B3[Block 3]\n    end\n    subgraph \"Tampered Chain\"\n        B2_T[Block 2 Tampered] -.->|Invalid Link| B3\n        B2_T --> B3_N[Block 3 Recalculated]\n    end\n    style B2_T fill:#f43f5e,stroke:#fff\n    style B3_N fill:#e2e8f0,stroke:#64748b"
    },
    {
        "id": "web3-7",
        "title": "What are full nodes, light nodes, and archive nodes?",
        "difficulty": "MEDIUM",
        "tags": ["#ARCHITECTURE", "#NODES"],
        "answer": "Nodes in a blockchain network can serve different roles based on the amount of data they store and the functions they perform.\n\n**Full Nodes** download and store the entire blockchain history. They independently verify every transaction and block against the protocol rules. They are the backbone of the network's security and decentralization, ensuring that no invalid blocks are accepted. They require significant storage and bandwidth.\n\n**Light Nodes** (or SPV nodes - Simplified Payment Verification) do not store the full blockchain. Instead, they only download block headers, which contain the Merkle root of transactions. They rely on full nodes to verify the details of transactions but can independently verify that a transaction is included in a block using Merkle proofs. They are suitable for mobile wallets and low-power devices.\n\n**Archive Nodes** are a special type of full node that not only stores the entire chain but also archives the historical state of the blockchain at every block. This allows querying the balance of an account or the state of a smart contract at any point in history, which is useful for block explorers and analytical tools.",
        "diagram": "graph TD\n    subgraph \"Archive Node\"\n        A1[Full Chain Data]\n        A2[Historical State Data]\n    end\n    subgraph \"Full Node\"\n        F1[Full Chain Data]\n        F2[Current State Only]\n    end\n    subgraph \"Light Node\"\n        L1[Block Headers Only]\n        L2[Queries Full Nodes]\n    end\n    style A1 fill:#0f172a,stroke:#a855f7\n    style F1 fill:#0f172a,stroke:#38bdf8\n    style L1 fill:#0f172a,stroke:#22c55e"
    },
    {
        "id": "web3-8",
        "title": "How does the block header differ from the block body?",
        "difficulty": "EASY",
        "tags": ["#FUNDAMENTALS", "#BLOCKCHAIN"],
        "answer": "A block in a blockchain is divided into two main parts: the block header and the block body. They serve distinct purposes in the operation and verification of the block.\n\nThe **Block Header** contains the metadata about the block. It is small in size but contains the critical information needed for mining and verification. Typical fields include:\n-   **Previous Block Hash**: The link to the parent block.\n-   **Merkle Root**: A single hash representing all transactions in the block.\n-   **Timestamp**: When the block was created.\n-   **Nonce**: A random number used in Proof-of-Work to find a valid hash.\n-   **Difficulty Target**: The threshold the hash must meet.\n\nThe **Block Body** contains the actual data being recorded, which is primarily the list of transactions included in that block. It makes up the bulk of the block's size. Light nodes only need to download headers to verify the chain's proof of work, while full nodes need both to verify transaction validity.",
        "diagram": "graph TD\n    subgraph \"Block Structure\"\n        subgraph \"Block Header (Metadata)\"\n            H1[Prev Hash]\n            H2[Merkle Root]\n            H3[Timestamp]\n            H4[Nonce]\n        end\n        subgraph \"Block Body (Transactions)\"\n            T1[Tx 1: A -> B]\n            T2[Tx 2: C -> D]\n            T3[Tx 3: E -> F]\n        end\n    end\n    H2 -.->|Summarizes| Block Body"
    },
    {
        "id": "web3-9",
        "title": "What is a fork in blockchain, and what is the difference between a hard fork and a soft fork?",
        "difficulty": "MEDIUM",
        "tags": ["#FUNDAMENTALS", "#BLOCKCHAIN"],
        "answer": "A fork occurs when a blockchain diverges into two potential paths forward. This can happen accidentally when two miners find a block at the same time, or intentionally when developers change the protocol rules.\n\n**Soft Fork**: A backward-compatible upgrade. The new rules are a subset of the old rules (they are more restrictive). Non-upgraded nodes will still accept blocks created by upgraded nodes because they still follow the old rules. However, upgraded nodes will reject blocks from non-upgraded nodes if they violate the new, tighter rules. Soft forks require only a majority of hash power to upgrade to avoid a split.\n\n**Hard Fork**: A non-backward-compatible upgrade. The new rules allow things that the old rules forbade (e.g., increasing block size). Non-upgraded nodes will reject blocks created by upgraded nodes because they violate the old rules. To continue on the same chain, all participants must upgrade their software. If a group refuses to upgrade, the chain splits into two separate, independent blockchains (e.g., Bitcoin and Bitcoin Cash).",
        "diagram": "graph TD\n    subgraph \"Hard Fork\"\n        H_B1[Block] --> H_B2[Block]\n        H_B2 --> H_B3_New[New Rule Block]\n        H_B2 --> H_B3_Old[Old Rule Block]\n    end\n    subgraph \"Soft Fork\"\n        S_B1[Block] --> S_B2[Block]\n        S_B2 --> S_B3[Stricter Rule Block]\n        S_B2 -.-> S_B3_Old[Old Rule Block - Orphaned]\n    end\n    style H_B3_New fill:#22c55e,stroke:#fff\n    style H_B3_Old fill:#f43f5e,stroke:#fff"
    },
    {
        "id": "web3-10",
        "title": "How does time-stamping work in a blockchain?",
        "difficulty": "MEDIUM",
        "tags": ["#FUNDAMENTALS", "#TIME"],
        "answer": "Time-stamping in a blockchain is the process of attaching a digital timestamp to each block to prove that the data existed at that time and to establish a chronological order of events. It is a critical component for resolving conflicts and preventing double-spending.\n\nWhen a block is created, the creator includes a Unix timestamp in the block header. However, in a decentralized network, there is no central clock to verify this timestamp. Blockchains solve this by using network-adjusted time and consensus rules. For example, in Bitcoin, a block's timestamp is considered valid if it is greater than the median timestamp of the previous 11 blocks and less than 2 hours in the future relative to the node's local time. This prevents miners from manipulating timestamps too drastically. The chain of linked blocks creates a verifiable timeline where any block is guaranteed to have been created after its parent.",
        "diagram": "graph LR\n    B1[Block N\nTS: 1600000000] --> B2[Block N+1\nTS: 1600000600]\n    B2 --> B3[Block N+2\nTS: 1600001200]\n    style B1 fill:#0f172a,stroke:#38bdf8\n    style B2 fill:#0f172a,stroke:#38bdf8\n    style B3 fill:#0f172a,stroke:#38bdf8"
    }
]

# Find the web3-blockchain domain
for domain in data:
    if domain.get('slug') == 'web3-blockchain':
        domain['questions'] = new_questions
        print(f"Added {len(new_questions)} questions to web3-blockchain.")
        break
else:
    print("Domain web3-blockchain not found.")

# Save the updated data
with open(file_path, 'w', encoding='utf8') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

print("File updated successfully.")
