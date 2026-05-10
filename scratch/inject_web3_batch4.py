import json
import os

file_path = r"c:\projects\roadmap\src\data\roadmap-data.json"

if not os.path.exists(file_path):
    print(f"File not found: {file_path}")
    exit(1)

batch4 = [
    {
        "id": "web3-31",
        "question": "How does EIP-1559 change Ethereum's fee market?",
        "difficulty": "Medium",
        "level": "advanced",
        "tags": ["#ETHEREUM", "#EIP1559", "#GAS"],
        "answer": "EIP-1559 overhauled Ethereum's fee mechanism. Previously, Ethereum used a first-price auction where users bid for block space. EIP-1559 introduced:\n\n1. **Base Fee**: A mandatory fee per gas that adjusts dynamically based on network congestion. This fee is **burned**, reducing ETH supply.\n2. **Priority Fee (Tip)**: An optional tip paid directly to validators to incentivize them to include the transaction.\n3. **Variable Block Size**: Blocks can double in size temporarily to handle spikes in demand.\n\nThis makes transaction fees more predictable and improves UX.",
        "diagram": "graph TD\n    User[User Tx] -->|Total Fee| Block[Block]\n    Block -->|Base Fee| Burn[Burned - Destroyed]\n    Block -->|Priority Fee| Validator[Validator]\n    style Burn fill:#f9f,stroke:#333"
    },
    {
        "id": "web3-32",
        "question": "What is Decentralized Identity (DID) and how does it work?",
        "difficulty": "Medium",
        "level": "basic",
        "tags": ["#DID", "#IDENTITY", "#W3C"],
        "answer": "Decentralized Identity (DID) is a standard for verifiable, decentralized digital identity. Unlike traditional IDs (managed by governments or companies), DIDs are fully controlled by the user.\n\nA DID is a URI that points to a **DID Document** on a blockchain or decentralized network. This document contains public keys and service endpoints, allowing the owner to prove ownership and sign data without relying on a central authority.",
        "diagram": "graph TD\n    User[User] -->|Controls| DID[DID: 'did:ethr:0x123...']\n    DID -->|Resolves to| Doc[DID Document]\n    Doc -->|Contains| PK[Public Keys]\n    Doc -->|Contains| Auth[Authentication Methods]\n    Doc -->|Points to| Service[Service Endpoints]"
    },
    {
        "id": "web3-33",
        "question": "What are Soulbound Tokens (SBT) and what are their use cases?",
        "difficulty": "Easy",
        "level": "basic",
        "tags": ["#SBT", "#NFT", "#IDENTITY"],
        "answer": "Soulbound Tokens (SBTs) are non-transferable NFTs. Once minted to a wallet (the \"Soul\"), they cannot be sold or transferred to another address.\n\n**Use Cases**:\n1. **Education Credentials**: Universities can issue degrees as SBTs.\n2. **Reputation/Attendance**: Proof of attendance at events (POAP) or contribution to a DAO.\n3. **Credit History**: Decentralized lending protocols can use SBTs to track repayment history without collateral.",
        "diagram": "graph LR\n    Issuer[University/DAO] -->|Mint| SBT[Soulbound Token]\n    SBT -->|Bound to| Soul[User Wallet]\n    Soul -->|Attempt Transfer| Fail[Denied - Non-Transferable]\n    style Fail fill:#f9f,stroke:#333"
    },
    {
        "id": "web3-34",
        "question": "Why did Rollups become the preferred scaling solution over Plasma?",
        "difficulty": "Hard",
        "level": "advanced",
        "tags": ["#SCALING", "#ROLLUPS", "#PLASMA"],
        "answer": "Plasma and Rollups are both L2 scaling solutions, but they differ in how they handle **Data Availability**.\n\n**Plasma**:\n- Kept transaction data off-chain.\n- Relied on fraud proofs for security.\n- **Problem**: If the Plasma operator withheld data, users couldn't prove their funds belonged to them to exit. This led to complex \"mass exit\" problems.\n\n**Rollups**:\n- Keep transaction data **on-chain** (on Layer 1) as `calldata` or blobs.\n- Solves the Data Availability problem because anyone can reconstruct the state of the L2 by looking at the L1 data.\n- This made Rollups much safer and easier to implement, leading to their dominance.",
        "diagram": "graph TD\n    subgraph \"Plasma\"\n        P_Tx[Transactions] --> P_State[Off-Chain State]\n        P_State -->|Only Header| L1_P[Layer 1]\n        note1[Data withheld? Users stuck!] \n    end\n    subgraph \"Rollups\"\n        R_Tx[Transactions] --> R_Data[Compressed Data]\n        R_Data -->|Posted to| L1_R[Layer 1]\n        note2[Data always available on L1] \n    end"
    },
    {
        "id": "web3-35",
        "question": "What is Client Diversity in Ethereum and why is it important?",
        "difficulty": "Medium",
        "level": "advanced",
        "tags": ["#ETHEREUM", "#CLIENTS", "#SECURITY"],
        "answer": "Ethereum nodes run software called \"clients\" to interact with the network. There are Execution clients (like Geth, Nethermind, Besu, Erigon) and Consensus clients (like Lighthouse, Prysm, Teku).\n\n**Client Diversity** means having a balanced distribution of nodes running different client software.\n\n**Importance**:\nIf a single client (e.g., Geth) is used by >66% of validators and that client has a critical bug, the network could finalize an invalid chain or split, leading to massive financial penalties (slashing) for those validators. Diversity ensures that a bug in one client doesn't take down the whole network.",
        "diagram": "graph TD\n    subgraph \"Unhealthy (Centralized)\"\n        Geth[Geth - 80%] --> Risk[High Risk of Total Failure]\n    end\n    subgraph \"Healthy (Diverse)\"\n        Nethermind[Nethermind - 30%] --> Safe[Network Resilient]\n        Besu[Besu - 25%] --> Safe\n        Geth2[Geth - 45%] --> Safe\n    end"
    },
    {
        "id": "web3-36",
        "question": "What is the Beacon Chain and what was its role in The Merge?",
        "difficulty": "Medium",
        "level": "advanced",
        "tags": ["#THE-MERGE", "#BEACON-CHAIN", "#POS"],
        "answer": "The Beacon Chain was the foundation of Ethereum's Proof of Stake network. It was launched in Dec 2020 as a separate chain running in parallel to the original Proof of Work chain.\n\nIts role was to manage the registry of validators, apply consensus rules, and coordinate the network.\n\nIn **The Merge** (Sept 2022), the original Ethereum execution layer merged with the Beacon Chain consensus layer. The Beacon Chain became the consensus engine for the unified Ethereum network, replacing Proof of Work entirely.",
        "diagram": "graph TD\n    subgraph \"Pre-Merge\"\n        PoW[Mainnet - PoW] --- Beacon[Beacon Chain - PoS]\n    end\n    subgraph \"The Merge\"\n        PoW -->|Execution Layer| Unified[Unified Ethereum]\n        Beacon -->|Consensus Layer| Unified\n    end"
    },
    {
        "id": "web3-37",
        "question": "How do Cross-Site Scripting (XSS) attacks affect Web3 Frontends?",
        "difficulty": "Medium",
        "level": "advanced",
        "tags": ["#SECURITY", "#XSS", "#FRONTEND"],
        "answer": "XSS in Web3 is particularly dangerous because frontends act as the interface to the user's wallet. If an attacker injects malicious JavaScript into a dApp frontend, they can:\n\n1. **Steal API keys** or session data.\n2. **Modify transaction parameters**: A user might think they are minting an NFT, but the malicious script changes the recipient address or function call to drain their wallet.\n3. **Phish for signatures**: Pop up fake wallet connection prompts to trick users into signing malicious messages or transactions.",
        "diagram": "graph TD\n    Attacker -->|Injects JS| Frontend[dApp Frontend]\n    User -->|Interacts| Frontend\n    Frontend -->|Malicious Script| Wallet[User Wallet]\n    Wallet -->|Signs Fake Tx| Blockchain[Blockchain]\n    style Attacker fill:#f9f,stroke:#333"
    },
    {
        "id": "web3-38",
        "question": "What are Merkle Mountain Ranges (MMR) and where are they used?",
        "difficulty": "Hard",
        "level": "advanced",
        "tags": ["#MMR", "#DATA-STRUCTURES", "#SCALING"],
        "answer": "A Merkle Mountain Range (MMR) is a modification of a Merkle Tree that allows for efficient appending of elements. Unlike a standard Merkle Tree (which requires knowing the total number of elements to build), an MMR is a list of perfectly balanced binary trees (the mountains).\n\n**Use Cases**:\nUsed in systems where data is append-only and we need to provide proofs of inclusion for historical data efficiently, such as in **Flyclient** (for light clients) and some privacy-focused blockchains like Grin.",
        "diagram": "graph TD\n    subgraph \"Peak 1\"\n        Root1 --> H12[Hash 1-2]\n        H12 --> H1[Hash 1]\n        H12 --> H2[Hash 2]\n    end\n    subgraph \"Peak 2\"\n        Root2 --> H3[Hash 3]\n    end\n    Root1 --> Final[Final Root]\n    Root2 --> Final"
    },
    {
        "id": "web3-39",
        "question": "Why is on-chain randomness hard and how does VRF solve it?",
        "difficulty": "Medium",
        "level": "advanced",
        "tags": ["#VRF", "#RANDOMNESS", "#CHAINLINK"],
        "answer": "Blockchains are deterministic systems. If a node generated a random number using its local clock or block hash, other nodes wouldn't be able to verify it and reach consensus. Block hashes can also be manipulated by miners/validators.\n\n**VRF (Verifiable Random Function)** solves this. It is a cryptographic primitive that takes a seed and a private key and produces a random number **and a proof**. \n\nChainlink VRF provides this off-chain. It generates a random number and posts it on-chain along with a cryptographic proof. The smart contract can verify the proof to ensure the number was generated fairly and without tampering.",
        "diagram": "graph TD\n    Contract -->|Request Randomness| VRF_Oracle[VRF Oracle]\n    VRF_Oracle -->|Generate| Rand[Random Number + Proof]\n    Rand -->|Callback| Contract\n    Contract -->|Verify Proof| Valid[Use Random Number]"
    },
    {
        "id": "web3-40",
        "question": "What is the Inactivity Leak in Ethereum PoS?",
        "difficulty": "Hard",
        "level": "advanced",
        "tags": ["#POS", "#CONSENSUS", "#ETHEREUM"],
        "answer": "The Inactivity Leak is a security mechanism in Ethereum's Proof of Stake. If more than 1/3 of validators go offline and the network stops finalizing blocks (which requires 2/3 agreement), the inactivity leak kicks in.\n\nOffline validators gradually lose their staked ETH. Their stake is \"leaked\" (burned) until they either come back online or their weight drops enough that the remaining online validators make up 2/3 of the active stake, allowing finality to resume.\n\nThis ensures the network can recover even if a massive portion of nodes goes offline permanently.",
        "diagram": "graph TD\n    Network[Network Stops Finalizing]\n    Network -->|>1/3 Nodes Offline| Leak[Inactivity Leak Active]\n    Leak -->|Gradually Burns| Stake[Offline Nodes' Stake]\n    Stake -->|Decreases| Weight[Total Active Weight Shifts]\n    Weight -->|Reaches 2/3| Finality[Finality Resumes]"
    }
]

with open(file_path, 'r', encoding='utf-8') as f:
    data = json.load(f)

found = False
for domain in data:
    if domain.get('slug') == 'web3-blockchain':
        found = True
        interview_vault = domain.get('interviewVault', [])
        
        # Check for duplicates by ID
        existing_ids = {q.get('id') for q in interview_vault}
        
        added_count = 0
        for new_q in batch4:
            if new_q['id'] not in existing_ids:
                interview_vault.append(new_q)
                added_count += 1
        
        domain['interviewVault'] = interview_vault
        print(f"Added {added_count} new questions to web3-blockchain.")
        break

if found:
    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print("File saved successfully.")
else:
    print("Domain 'web3-blockchain' not found.")
