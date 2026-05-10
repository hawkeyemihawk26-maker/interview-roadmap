import json
import os

filepath = r"c:\projects\roadmap\src\data\roadmap-data.json"

with open(filepath, "r", encoding="utf-8") as f:
    data = json.load(f)

# Find web3-blockchain
web3_domain = None
for item in data:
    if item.get("slug") == "web3-blockchain":
        web3_domain = item
        break

if not web3_domain:
    print("Web3 domain not found!")
    exit(1)

vault = web3_domain.get("interviewVault", [])

batch7 = [
    {
        "id": "web3-61",
        "question": "Explain the concept of Zero-Knowledge Proofs (ZKPs) and the difference between Interactive and Non-Interactive ZKPs (like zk-SNARKs).",
        "difficulty": "Hard",
        "level": "advanced",
        "tags": ["#ZKP", "#Cryptography", "#Privacy"],
        "answer": "A Zero-Knowledge Proof (ZKP) allows one party (the prover) to prove to another party (the verifier) that a statement is true without revealing any information beyond the validity of the statement itself.\\n\\n### Interactive ZKPs:\\n- Requires the prover and verifier to communicate back and forth in multiple rounds.\\n- The verifier sends challenges, and the prover sends responses.\\n- Not suitable for blockchains because both parties must be online at the same time.\\n\\n### Non-Interactive ZKPs (e.g., zk-SNARKs):\\n- The prover can generate the proof on their own and send it to the verifier.\\n- The verifier can check the proof at any time without further interaction.\\n- Perfect for blockchains where proofs are posted on-chain and verified by nodes asynchronously.",
        "diagram": """graph TD
    subgraph Interactive ZKP
    P1[Prover] -->|1. Commitment| V1[Verifier]
    V1 -->|2. Challenge| P1
    P1 -->|3. Response| V1
    end
    subgraph Non-Interactive ZKP
    P2[Prover] -->|Generate Proof| Proof[Proof Object]
    Proof -->|Verify at any time| V2[Verifier]
    end
    style Proof fill:#9f9,stroke:#333"""
    },
    {
        "id": "web3-62",
        "question": "How do 'Paymasters' function in ERC-4337 (Account Abstraction)? Give an example of a sponsorship use case.",
        "difficulty": "Medium",
        "level": "advanced",
        "tags": ["#ERC4337", "#AccountAbstraction", "#UX"],
        "answer": "In ERC-4337, Paymasters are smart contracts that can sponsor gas fees for users, enabling a much better user experience.\\n\\n### Mechanism:\\n1. The user creates a `UserOperation` (transaction) and specifies a Paymaster.\\n2. The Bundler sends the operation to the Paymaster contract to check if it's willing to pay for the transaction.\\n3. If approved, the Paymaster pays the gas fees in native token (e.g., ETH) to the Bundler.\\n\\n### Use Cases:\\n- **dApp Sponsorship**: A game pays the gas fees for its players to reduce friction.\\n- **ERC-20 Gas Payment**: A user pays the Paymaster in USDC, and the Paymaster pays the Bundler in ETH, allowing the user to transact without holding native ETH.",
        "diagram": """graph TD
    User[User Wallet] -->|UserOp| Bundler[Bundler]
    Bundler -->|Query| Paymaster[Paymaster Contract]
    Paymaster -->|Validate & Approve| Bundler
    Bundler -->|Execute Tx| Chain[Blockchain]
    Paymaster -->|Pays Gas in ETH| Bundler
    User -.->|Optional: Pays in USDC| Paymaster
    style Paymaster fill:#ff9,stroke:#333"""
    },
    {
        "id": "web3-63",
        "question": "Compare cross-chain bridges based on lock-and-mint vs. atomic swaps. What are the security risks of bridges?",
        "difficulty": "Hard",
        "level": "advanced",
        "tags": ["#Bridges", "#Interoperability", "#Security"],
        "answer": "Bridges enable assets and data to move between different blockchain networks.\\n\\n### 1. Lock-and-Mint:\\n- **Mechanism**: You lock Asset X in a smart contract on Chain A. The bridge detects this and mints a 'wrapped' version of Asset X on Chain B.\\n- **Risk**: The locked assets on Chain A become a massive 'honeypot' for hackers. If the bridge contract is exploited, the wrapped assets on Chain B become under-collateralized and worthless.\\n\\n### 2. Atomic Swaps:\\n- **Mechanism**: Users trade directly across chains using Hashed Timelock Contracts (HTLCs). No assets are locked in a central bridge contract.\\n- **Risk**: Low liquidity and poor user experience compared to lock-and-mint.",
        "diagram": """graph LR
    subgraph Chain A
    UserA[User] -->|Lock 1 BTC| BridgeA[Bridge Contract]
    end
    subgraph Bridge Relayer
    BridgeA -->|Event| Relayer[Relayer/Validator]
    end
    subgraph Chain B
    Relayer -->|Mint| BridgeB[Bridge Contract]
    BridgeB -->|1 wBTC| UserB[User]
    end
    style BridgeA fill:#f99,stroke:#333
    style BridgeB fill:#bbf,stroke:#333"""
    },
    {
        "id": "web3-64",
        "question": "What are Verifiable Credentials (VCs) and Decentralized Identifiers (DIDs)? How do they enable self-sovereign identity?",
        "difficulty": "Medium",
        "level": "advanced",
        "tags": ["#Identity", "#DID", "#Privacy"],
        "answer": "Verifiable Credentials (VCs) and Decentralized Identifiers (DIDs) are the building blocks of decentralized identity (DeID).\\n\\n### Decentralized Identifiers (DIDs):\\n- A new type of identifier that is globally unique, resolvable with high availability, and cryptographically verifiable. They are anchored on a blockchain or decentralized network.\\n\\n### Verifiable Credentials (VCs):\\n- Digital credentials that are tamper-evident and cryptographically signed. An issuer (like a university or government) signs a claim about a holder (user).\\n\\n### Self-Sovereign Identity (SSI):\\n- Users hold their own VCs in digital wallets and can present them to verifiers (like an employer) without relying on a central authority (like Google or Facebook) to verify them.",
        "diagram": """graph TD
    Issuer[Issuer: e.g., University] -->|Signs VC| Holder[Holder: User Wallet]
    Holder -->|Presents Proof| Verifier[Verifier: e.g., Employer]
    Verifier -->|Verifies DID| Blockchain[Blockchain/DID Registry]
    style Holder fill:#f9f,stroke:#333"""
    },
    {
        "id": "web3-65",
        "question": "Deep dive into the 'Challenge Period' in Optimistic Rollups. Why is it needed, and how does it affect user experience?",
        "difficulty": "Hard",
        "level": "advanced",
        "tags": ["#Layer2", "#OptimisticRollups", "#Scaling"],
        "answer": "Optimistic Rollups (like Optimism and Arbitrum) process transactions off-chain and assume they are valid by default ('optimistic').\\n\\n### Why the Challenge Period is Needed:\\n- To ensure security, there is a time window (usually 7 days) called the Challenge Period.\\n- During this time, anyone (validators called 'sequencers' or 'challengers') can submit a **Fraud Proof** to prove that a batch of transactions was invalid.\\n- If a fraud proof is successful, the invalid transactions are reverted, and the malicious sequencer is penalized.\\n\\n### Impact on UX:\\n- **Withdrawal Delay**: When a user wants to bridge funds from the L2 rollup back to the L1 Ethereum mainnet, they must wait for the 7-day challenge period to expire to ensure no fraud occurred.",
        "diagram": """sequenceDiagram
    participant User
    participant L2 as Layer 2 Rollup
    participant L1 as Layer 1 Ethereum
    
    User->>L2: Execute Transaction
    L2->>L1: Post Batch (Optimistic)
    Note over L1: 7-Day Challenge Window Opens
    Note over L1: Challengers verify data
    Note over L1: 7 days pass...
    L1->>L1: Finalize State
    User->>L1: Withdraw Funds (Available now)"""
    },
    {
        "id": "web3-66",
        "question": "What is MEV-Boost, and how does it separate the roles of block builders and block proposers in Ethereum?",
        "difficulty": "Hard",
        "level": "advanced",
        "tags": ["#MEV", "#Ethereum", "#Infrastructure"],
        "answer": "MEV-Boost is an implementation of Proposer-Builder Separation (PBS) for Ethereum, created by Flashbots to mitigate the centralizing effects of Maximal Extractable Value (MEV).\\n\\n### The Problem Before MEV-Boost:\\n- Sophisticated validators with advanced searcher algorithms could extract more MEV than smaller validators, leading to centralization.\\n\\n### The Solution (PBS):\\n- **Block Builders**: Specialized actors who bundle transactions to maximize profit (including MEV) and create full blocks. They offer these blocks to proposers.\\n- **Block Proposers (Validators)**: They receive block headers and bids from builders via a neutral relay. They simply select the block with the highest bid without seeing the transactions inside until they sign it. This democratizes MEV access for all validators.",
        "diagram": """graph LR
    Searcher[Searchers] -->|Find MEV| Builder[Block Builders]
    Builder -->|Submit Blocks| Relay[Relays]
    Relay -->|Send Bids| Proposer[Block Proposers / Validators]
    Proposer -->|Sign Highest Bid| Chain[Ethereum Blockchain]
    style Relay fill:#ff9,stroke:#333"""
    },
    {
        "id": "web3-67",
        "question": "Explain the Proxy Pattern for smart contract upgradability. What is a 'Storage Collision' and how is it prevented?",
        "difficulty": "Hard",
        "level": "advanced",
        "tags": ["#SmartContracts", "#Upgradability", "#Security"],
        "answer": "Smart contracts are immutable by default. To upgrade them, developers use the Proxy Pattern.\\n\\n### Mechanism:\\n- A **Proxy Contract** holds the state (variables) and receives all user calls.\\n- It uses `delegatecall` to forward the execution to an **Implementation Contract** which contains the logic.\\n- To upgrade, the proxy is updated to point to a new implementation contract.\\n\\n### Storage Collision:\\n- Solidity assigns variables to storage slots sequentially (Slot 0, Slot 1...).\\n- If Implementation V2 declares variables in a different order than V1, it might overwrite the proxy's storage incorrectly.\\n- **Prevention**: Using unstructured storage (e.g., ERC-1967) or inheriting the exact same storage layout in the new contract.",
        "diagram": """graph TD
    User[User] -->|Calls| Proxy[Proxy Contract (State)]
    Proxy -->|delegatecall| V1[Implementation V1 (Logic)]
    Admin[Admin] -->|Upgrade| Proxy
    Proxy -->|delegatecall| V2[Implementation V2 (New Logic)]
    style Proxy fill:#bbf,stroke:#333"""
    },
    {
        "id": "web3-68",
        "question": "Compare IPFS and Arweave for decentralized storage. Discuss the differences in their economic models.",
        "difficulty": "Medium",
        "level": "advanced",
        "tags": ["#Storage", "#IPFS", "#Arweave"],
        "answer": "Both protocols offer decentralized storage, but they serve different use cases based on their persistence models.\\n\\n### IPFS (InterPlanetary File System):\\n- **Model**: Location-independent content addressing. Files are identified by their hash (CID).\\n- **Persistence**: Not guaranteed by default. Nodes must 'pin' files to keep them available. Often used with pinning services like Pinata (subscription model).\\n- **Use Case**: Dynamic dApp frontends, NFT metadata (if pinned properly).\\n\\n### Arweave:\\n- **Model**: Permanent storage on a block-like structure called a blockweave.\\n- **Persistence**: Guaranteed by an endowment model. Users pay a one-time fee upfront that covers the cost of storing data for 200+ years.\\n- **Use Case**: Archiving historical data, permanent web pages, immutable NFT assets.",
        "diagram": """graph TD
    IPFS[IPFS] -->|Requires| Pinning[Active Pinning by Nodes]
    IPFS -->|Pricing| Subscription[Pay monthly or lose data]
    Arweave[Arweave] -->|Uses| Endowment[Storage Endowment Pool]
    Arweave -->|Pricing| OneTime[Pay once, store forever]
    style IPFS fill:#bbf,stroke:#333
    style Arweave fill:#f9f,stroke:#333"""
    },
    {
        "id": "web3-69",
        "question": "What is ERC-1155, and how does it optimize gas costs compared to managing multiple ERC-20 and ERC-721 tokens?",
        "difficulty": "Medium",
        "level": "advanced",
        "tags": ["#Standards", "#ERC1155", "#NFTs"],
        "answer": "ERC-1155 is a multi-token standard that allows a single smart contract to manage any combination of fungible tokens, non-fungible tokens (NFTs), and semi-fungible tokens.\\n\\n### Gas Optimization:\\n- In standard ERC-20 or ERC-721, if you want to transfer 5 different items to a user, you must make 5 separate transaction calls, paying gas for each.\\n- ERC-1155 introduces **Batch Transfers**, allowing you to transfer multiple token IDs in a single transaction, significantly reducing gas costs.\\n- It is highly popular in Web3 gaming where players own multiple types of assets (e.g., fungible gold coins and non-fungible legendary swords).",
        "diagram": """graph TD
    subgraph ERC-1155 Single Contract
    ID1[ID 1: Gold Coins - Fungible]
    ID2[ID 2: Sword - NFT]
    ID3[ID 3: Shield - NFT]
    end
    Contract[Contract] -->|Batch Transfer| User[User Wallet]
    style Contract fill:#9f9,stroke:#333"""
    },
    {
        "id": "web3-70",
        "question": "What is a Re-entrancy attack, and how do you protect a smart contract against it using the Checks-Effects-Interactions pattern?",
        "difficulty": "Hard",
        "level": "advanced",
        "tags": ["#Security", "#SmartContracts", "#Reentrancy"],
        "answer": "A Re-entrancy attack occurs when a contract calls an external untrusted contract before updating its own state. The untrusted contract can call back into the original contract recursively, draining funds before the state updates.\\n\\n### Protection: Checks-Effects-Interactions Pattern:\\n1. **Checks**: Validate conditions first (e.g., does the user have enough balance?).\\n2. **Effects**: Update the state next (e.g., reduce user balance to zero).\\n3. **Interactions**: Perform external calls last (e.g., transfer the actual funds).\\n\\nBy updating the state *before* the external call, the recursive call will fail the check because the balance is already zero.",
        "diagram": """sequenceDiagram
    participant Victim
    participant Attacker
    
    Attacker->>Victim: Withdraw Funds
    Victim->>Victim: Checks: Has Balance? Yes
    Victim->>Attacker: Transfer ETH (Interaction)
    Note over Attacker: Fallback function triggered
    Attacker->>Victim: Withdraw Funds (Re-enter)
    Victim->>Victim: Checks: Has Balance? Yes (Not updated yet!)
    Victim->>Attacker: Transfer ETH again
    Note over Victim: Balance only updated after loops end"""
    }
]

vault.extend(batch7)

with open(filepath, "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

print(f"Successfully added {len(batch7)} questions. Total questions now: {len(vault)}")
