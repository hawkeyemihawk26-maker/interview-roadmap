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

batch5 = [
    {
        "id": "web3-41",
        "question": "What is MEV (Maximal Extractable Value), and how does it affect Ethereum users? Discuss solutions like Flashbots.",
        "difficulty": "Hard",
        "level": "advanced",
        "tags": ["#MEV", "#Ethereum", "#DeFi"],
        "answer": "Maximal Extractable Value (MEV) refers to the maximum value that can be extracted from block production in excess of the standard block reward and gas fees by including, excluding, and changing the order of transactions in a block.\\n\\n### How it affects users:\\n1. **Frontrunning**: A bot sees a user's transaction in the mempool and places a similar transaction with a higher gas price to be executed first.\\n2. **Sandwich Attacks**: A bot places a buy order before a user's large purchase and a sell order immediately after, profiting from the price impact caused by the user.\\n\\n### Solutions:\\n**Flashbots** is a research and development organization formed to mitigate the negative externalities of MEV. They introduced **MEV-Geth** and **MEV-Boost**, which create a private communication channel between users/searchers and block builders/validators. Transactions sent through Flashbots bypass the public mempool, preventing frontrunning and sandwich attacks.",
        "diagram": """graph TD
    User[User Transaction] -->|Public Mempool| Attacker[MEV Bot/Attacker]
    Attacker -->|Frontrun/Sandwich| Builder[Block Builder]
    User -->|Private RPC Flashbots| Builder
    Builder -->|Profitable Block| Validator[Validator]
    style User fill:#f9f,stroke:#333,stroke-width:2px
    style Attacker fill:#f99,stroke:#333,stroke-width:2px
    style Builder fill:#9f9,stroke:#333,stroke-width:2px"""
    },
    {
        "id": "web3-42",
        "question": "Explain the architecture and security risks of Cross-Chain Bridges. What is the difference between 'Lock and Mint' and 'Burn and Mint'?",
        "difficulty": "Hard",
        "level": "advanced",
        "tags": ["#Bridges", "#Security", "#Interoperability"],
        "answer": "Cross-chain bridges allow the transfer of assets and data between different blockchain networks. They are critical for interoperability but are also high-value targets for hackers.\\n\\n### Lock and Mint vs. Burn and Mint:\\n1. **Lock and Mint**: Assets are locked in a smart contract on the source chain, and an equivalent amount of wrapped assets is minted on the destination chain. (e.g., WBTC on Ethereum). Risk: If the source contract is hacked, the wrapped assets become unbacked.\\n2. **Burn and Mint**: Assets are destroyed (burned) on the source chain, and native assets are created (minted) on the destination chain. This is typically used when an asset has native issuance rights on both chains.\\n\\n### Security Risks:\\n- **Smart Contract Vulnerabilities**: Bugs in the lock/unlock logic.\\n- **Validator Compromise**: If the bridge relies on a multi-sig or a set of validators, compromising them allows stealing assets.",
        "diagram": """sequenceDiagram
    participant User
    participant ChainA as Source Chain
    participant Bridge as Bridge Relayer
    participant ChainB as Destination Chain
    
    User->>ChainA: Lock Asset (e.g., 1 ETH)
    ChainA->>Bridge: Event: Asset Locked
    Bridge->>ChainB: Verify & Command Mint
    ChainB->>User: Mint Wrapped Asset (e.g., 1 wETH)"""
    },
    {
        "id": "web3-43",
        "question": "What is 'Restaking' (e.g., EigenLayer), and how does it extend Ethereum's security? What are the risks involved?",
        "difficulty": "Hard",
        "level": "advanced",
        "tags": ["#Restaking", "#Ethereum", "#EigenLayer"],
        "answer": "Restaking is a primitive that enables users to use their staked ETH or Liquid Staking Tokens (LSTs) to secure external modules (like oracles, data availability layers, or sidechains) on Ethereum.\\n\\n### How it works:\\nUsers opt-in to new slashing conditions on their staked ETH in exchange for additional rewards. This allows new services (Actively Validated Services or AVS) to tap into Ethereum's massive security pool without having to bootstrap their own validator set.\\n\\n### Risks:\\n1. **Slashing Risk Multiplication**: A validator could be slashed not just for Ethereum rules, but also for rules of the restaked services.\\n2. **Systemic Risk**: If a large portion of ETH is restaked and a protocol failure occurs, it could threaten the consensus of Ethereum itself.",
        "diagram": """graph LR
    ETH[Staked ETH] -->|Secures| Ethereum[Ethereum Network]
    ETH -->|Opt-in Restaking| EigenLayer[EigenLayer Protocol]
    EigenLayer -->|Secures| AVS1[Oracle Service]
    EigenLayer -->|Secures| AVS2[DA Layer]
    style ETH fill:#ff9,stroke:#333
    style Ethereum fill:#bbf,stroke:#333
    style EigenLayer fill:#bfb,stroke:#333"""
    },
    {
        "id": "web3-44",
        "question": "Compare zk-SNARKs and zk-STARKs. What are the trade-offs in terms of setup, proof size, and post-quantum security?",
        "difficulty": "Hard",
        "level": "advanced",
        "tags": ["#ZK", "#Cryptography", "#Layer2"],
        "answer": "Both are Zero-Knowledge proof systems but have different cryptographic foundations and trade-offs.\\n\\n### zk-SNARKs (Succinct Non-Interactive Argument of Knowledge):\\n- **Trusted Setup**: Usually requires a trusted setup phase (though newer variants like Halo don't).\\n- **Proof Size**: Very small (hundreds of bytes), making them cheap to verify on-chain.\\n- **Security**: Relies on elliptic curves; not post-quantum secure.\\n\\n### zk-STARKs (Succinct Transparent Argument of Knowledge):\\n- **Transparent**: No trusted setup required (uses collision-resistant hash functions).\\n- **Proof Size**: Much larger (tens of kilobytes), leading to higher on-chain verification costs.\\n- **Security**: Post-quantum secure.",
        "diagram": """graph TD
    ZK[Zero Knowledge Proofs] --> SNARK[zk-SNARK]
    ZK --> STARK[zk-STARK]
    SNARK -->|Pro| SmallSize[Small Proof Size]
    SNARK -->|Con| TrustedSetup[Needs Trusted Setup*]
    STARK -->|Pro| Transparent[No Trusted Setup]
    STARK -->|Pro| Quantum[Post-Quantum Secure]
    STARK -->|Con| LargeSize[Large Proof Size]"""
    },
    {
        "id": "web3-45",
        "question": "In ERC-4337 (Account Abstraction), what is a 'Paymaster,' and how does it enable sponsored transactions?",
        "difficulty": "Medium",
        "level": "advanced",
        "tags": ["#ERC4337", "#AccountAbstraction", "#UX"],
        "answer": "In ERC-4337, a **Paymaster** is a specialized smart contract that can sponsor gas fees for users, enabling a better user experience.\\n\\n### Capabilities:\\n1. **Gas Sponsorship**: The Paymaster pays the ETH gas fee for the user's transaction. This is useful for onboarding users without requiring them to hold ETH first.\\n2. **ERC-20 Gas Payment**: The Paymaster accepts payment in an ERC-20 token (like USDC) from the user and pays the equivalent ETH gas fee to the network.\\n\\n### Flow:\\nThe EntryPoint contract calls the Paymaster to validate if it is willing to pay for the transaction before executing it.",
        "diagram": """sequenceDiagram
    participant User
    participant Wallet as Smart Contract Wallet
    participant EP as EntryPoint Contract
    participant PM as Paymaster Contract
    
    User->>EP: Send UserOperation
    EP->>PM: validatePaymasterUserOp()
    PM-->>EP: Approved (I'll pay)
    EP->>Wallet: Execute Transaction
    EP->>PM: Post-Op (Charge PM or adjust balance)"""
    },
    {
        "id": "web3-46",
        "question": "What is Data Availability (DA) in the context of modular blockchains? Compare Celestia's approach to Ethereum's Danksharding.",
        "difficulty": "Hard",
        "level": "advanced",
        "tags": ["#DataAvailability", "#Celestia", "#ModularBlockchains"],
        "answer": "Data Availability ensures that all transaction data for a block is published and accessible to all network participants, allowing anyone to reconstruct the state and verify transactions.\\n\\n### Approaches:\\n1. **Celestia**: A dedicated DA layer. It does not execute transactions; it only orders them and guarantees their availability using Data Availability Sampling (DAS).\\n2. **Ethereum (Danksharding/EIP-4844)**: Ethereum introduces 'blobs' of data that are attached to blocks but are not accessible to the EVM execution. They are stored temporarily (a few weeks) on consensus nodes, providing cheap DA for rollups.",
        "diagram": """graph TD
    subgraph Monolithic
    M_Exec[Execution] + M_Cons[Consensus] + M_DA[Data Availability]
    end
    subgraph Modular
    Rollup[Rollup - Execution] --> Ethereum[Ethereum - Settlement/Consensus]
    Rollup --> Celestia[Celestia - Data Availability]
    end
    style Monolithic fill:#f9f,stroke:#333
    style Modular fill:#bbf,stroke:#333"""
    },
    {
        "id": "web3-47",
        "question": "Explain the difference between Fraud Proofs (Optimistic Rollups) and Validity Proofs (ZK Rollups). Why is the withdrawal period different?",
        "difficulty": "Medium",
        "level": "advanced",
        "tags": ["#Layer2", "#Rollups", "#Scaling"],
        "answer": "Both are Layer 2 scaling solutions that bundle transactions and settle them on Ethereum, but they use different security models.\\n\\n### Optimistic Rollups (Fraud Proofs):\\n- **Mechanism**: Assume transactions are valid. If someone detects invalid state, they submit a fraud proof.\\n- **Withdrawal Delay**: Typically 7 days, to allow time for challenges.\\n\\n### ZK Rollups (Validity Proofs):\\n- **Mechanism**: Every batch includes a cryptographic proof (SNARK/STARK) proving the transactions are valid.\\n- **Withdrawal Delay**: Immediate (or as soon as the proof is verified on L1), because validity is proven mathematically upfront.",
        "diagram": """graph LR
    OR[Optimistic Rollup] -->|Assumes Valid| L1_1[Ethereum]
    OR -->|Challenge Period 7 Days| Finality1[Finality]
    ZKR[ZK Rollup] -->|Generates Proof| L1_2[Ethereum]
    L1_2 -->|Instant Verification| Finality2[Finality]"""
    },
    {
        "id": "web3-48",
        "question": "Describe the 'Re-entrancy' attack in Solidity. How does the 'Checks-Effects-Interactions' pattern prevent it?",
        "difficulty": "Medium",
        "level": "advanced",
        "tags": ["#Solidity", "#Security", "#SmartContracts"],
        "answer": "A re-entrancy attack occurs when a vulnerable contract calls an external untrusted contract, and the untrusted contract calls back into the vulnerable contract before the first execution is complete.\\n\\n### Prevention:\\n**Checks-Effects-Interactions Pattern**:\\n1. **Checks**: Validate conditions (e.g., `require(balance >= amount)`).\\n2. **Effects**: Update state variables (e.g., `balance -= amount`).\\n3. **Interactions**: Perform external calls (e.g., `transfer(amount)`).\\n\\nBy updating the state *before* making the external call, the attacker cannot re-enter and exploit the contract because the state already reflects the deduction.",
        "diagram": """sequenceDiagram
    participant Victim as Vulnerable Contract
    participant Attacker as Attacker Contract
    
    Attacker->>Victim: withdraw()
    Victim->>Attacker: send funds (External Call)
    Note over Attacker: Re-enters before state updates!
    Attacker->>Victim: withdraw() again
    Victim->>Attacker: send funds again..."""
    },
    {
        "id": "web3-49",
        "question": "How do blockchains handle Sybil attacks at the P2P layer and consensus layer?",
        "difficulty": "Medium",
        "level": "advanced",
        "tags": ["#P2P", "#Consensus", "#Security"],
        "answer": "A Sybil attack occurs when an attacker creates a large number of pseudonymous identities to gain disproportionate influence.\\n\\n### Prevention at Consensus Layer:\\nBlockchains use economic costs to make Sybil attacks unfeasible:\\n- **Proof of Work (PoW)**: Identity is tied to computational power (energy cost).\\n- **Proof of Stake (PoS)**: Identity is tied to capital locked (slashing risk).\\n\\n### Prevention at P2P Layer:\\n- **IP Limiting**: Restricting connections per IP.\\n- **Node Reputation**: Peer discovery mechanisms prioritize long-standing nodes.",
        "diagram": """graph TD
    Attacker[Attacker] -->|Creates| ID1[Fake ID 1]
    Attacker -->|Creates| ID2[Fake ID 2]
    Attacker -->|Creates| ID3[Fake ID 3]
    ID1 & ID2 & ID3 -->|Overwhelm| Network[P2P Network]
    Network -->|Solution: PoS/PoW| Cost[Economic Cost Barrier]"""
    },
    {
        "id": "web3-50",
        "question": "How does a Zero-Knowledge mixer like Tornado Cash work conceptually to provide transaction privacy?",
        "difficulty": "Hard",
        "level": "advanced",
        "tags": ["#Privacy", "#ZK", "#Ethereum"],
        "answer": "Tornado Cash breaks the on-chain link between source and destination addresses using smart contracts and zero-knowledge proofs.\\n\\n### Concept:\\n1. **Deposit**: User deposits assets into the pool and generates a secret (nullifier and commitment). The commitment is added to a Merkle tree in the contract.\\n2. **Withdrawal**: To withdraw, the user provides a ZK-SNARK proof. This proof demonstrates that the user knows the secret to *some* commitment in the Merkle tree without revealing *which* one. It also reveals the nullifier hash to prevent double spending.",
        "diagram": """graph LR
    AddrA[Address A] -->|Deposit + Secret| Pool[Tornado Cash Pool]
    Pool -->|Merkle Tree of Deposits| MT[Merkle Tree]
    Secret -->|Generate ZK Proof| Proof[ZK Proof]
    Proof -->|Verify| Contract[Mixer Contract]
    Contract -->|Withdraw| AddrB[Address B]
    style Pool fill:#bbf,stroke:#333"""
    }
]

vault.extend(batch5)

with open(filepath, "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

print(f"Successfully added {len(batch5)} questions. Total questions now: {len(vault)}")
