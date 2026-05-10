import json
import os

def inject_batch9():
    file_path = "src/data/roadmap-data.json"
    
    if not os.path.exists(file_path):
        print(f"Error: {file_path} not found.")
        return

    with open(file_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    # Find the web3-blockchain domain
    web3_domain = None
    for item in data:
        if item.get("slug") == "web3-blockchain":
            web3_domain = item
            break

    if not web3_domain:
        print("Error: web3-blockchain domain not found.")
        return

    # Initialize interviewVault if it doesn't exist
    if "interviewVault" not in web3_domain:
        web3_domain["interviewVault"] = []

    batch9_questions = [
        {
            "id": "web3-81",
            "question": "What are Soulbound Tokens (SBTs) and how do they differ from standard NFTs?",
            "answer": "Soulbound Tokens (SBTs) are non-transferable digital identity tokens that represent a person's or entity's characteristics, features, traits, or achievements. Unlike standard NFTs (ERC-721 or ERC-1155), which can be sold or transferred to another wallet, SBTs are permanently bound to the wallet that receives them. They are designed to build a decentralized society (DeSoc) by encoding trust, reputation, and credentials on-chain.\n\nSBTs can represent university degrees, professional certifications, event attendance (like POAPs but non-transferable), or credit history. If a wallet (a 'Soul') has an SBT representing a medical degree, they cannot sell that degree to another user. This makes them ideal for reputation-based systems and decentralized governance where voting power shouldn't be buyable.",
            "diagram": "graph TD\n    UserA[User A Wallet]\n    UserB[User B Wallet]\n    NFT[Standard NFT]\n    SBT[Soulbound Token]\n    \n    UserA -->|Can Transfer| NFT\n    NFT -->|To| UserB\n    \n    UserA -->|Bound To| SBT\n    SBT -.->|Cannot Transfer| UserB\n    \n    style SBT fill:#f9f,stroke:#333,stroke-width:2px"
        },
        {
            "id": "web3-82",
            "question": "Explain EIP-4337 and how Account Abstraction works without a consensus layer change.",
            "answer": "EIP-4337 introduces Account Abstraction without modifying the core Ethereum consensus layer. Traditionally, Ethereum has two types of accounts: Externally Owned Accounts (EOAs) controlled by private keys, and Contract Accounts controlled by code. EIP-4337 allows users to use smart contract wallets as their primary accounts, enabling features like social recovery, batch transactions, and gas payment in any token.\n\nIt achieves this by introducing a separate mempool for 'UserOperations'. Users send UserOperations to a dedicated pool. 'Bundlers' take these operations, package them into a single transaction, and submit them to a global 'EntryPoint' smart contract. The EntryPoint contract validates and executes the operations, interacting with the user's smart contract wallet and optional 'Paymasters' (which can sponsor gas).",
            "diagram": "sequenceDiagram\n    autonumber\n    actor User\n    participant SCW as Smart Contract Wallet\n    participant Bundler\n    participant EntryPoint as EntryPoint Contract\n    participant Paymaster\n    \n    User->>Bundler: Send UserOperation\n    Bundler->>EntryPoint: handleOps([UserOps])\n    EntryPoint->>SCW: Validate Operation\n    EntryPoint->>Paymaster: Validate Gas Sponsorship (Optional)\n    EntryPoint->>SCW: Execute Operation\n    EntryPoint->>Bundler: Refund Gas"
        },
        {
            "id": "web3-83",
            "question": "What is Maximal Extractable Value (MEV) and how does Flashbots mitigate its negative effects?",
            "answer": "Maximal Extractable Value (MEV) refers to the maximum value that can be extracted from block production in excess of the standard block reward and gas fees by including, excluding, and reordering transactions. Common forms include frontrunning (placing a transaction before a known pending transaction), backrunning, and sandwich attacks (placing transactions both before and after to profit from price slippage).\n\nFlashbots is a research and development organization that aims to mitigate the negative externalities of MEV (like high gas fees and network congestion). They introduced MEV-Geth and the Flashbots Auction, a permissionless, transparent, and fair ecosystem for efficient MEV extraction. Searchers find MEV opportunities and send bundles of transactions directly to block builders via a private RPC, bypassing the public mempool. This prevents frontrunning among searchers and reduces network spam.",
            "diagram": "graph LR\n    User[User Transaction]\n    Mempool[Public Mempool]\n    Searcher[MEV Searcher]\n    Builder[Block Builder]\n    Proposer[Validator/Proposer]\n    \n    User --> Mempool\n    Searcher -->|Monitors| Mempool\n    Searcher -->|Creates Bundle| Builder\n    Builder -->|Sends Block| Proposer\n    \n    style Searcher fill:#ffd2aa,stroke:#333\n    style Builder fill:#aaffaa,stroke:#333\n    style Proposer fill:#aaaaff,stroke:#333"
        },
        {
            "id": "web3-84",
            "question": "How do Cross-Chain Bridges work, and what are the primary security risks associated with them?",
            "answer": "Cross-chain bridges enable the transfer of assets and data between independent blockchain networks. They generally fall into two categories: trusted (relying on a central entity or federation) and trustless (relying on smart contracts and cryptography). The most common mechanism is the 'Lock-and-Mint' model.\n\nIn Lock-and-Mint, a user locks native assets (e.g., ETH) in a smart contract on the source chain. A bridge oracle or validator set detects this and triggers the minting of a wrapped asset (e.g., wETH) on the destination chain. To return, the wrapped asset is burned, and the native asset is unlocked.\n\nSecurity risks are immense because bridges hold massive amounts of locked collateral, making them prime hacker targets. Risks include: smart contract vulnerabilities, oracle manipulation, compromised validator keys (51% attacks on the bridge consensus), and economic attacks.",
            "diagram": "graph LR\n    subgraph Source Chain\n        UserA[User] -->|Lock Asset| BridgeA[Source Bridge Contract]\n    end\n    subgraph Relayer/Oracle\n        BridgeA -->|Event| Monitor[Relayer/Validator Set]\n        Monitor -->|Verify & Sign| BridgeB\n    end\n    subgraph Destination Chain\n        BridgeB[Dest Bridge Contract] -->|Mint Wrapped Asset| UserB[User]\n    end"
        },
        {
            "id": "web3-85",
            "question": "What is Decentralized Science (DeSci) and how does it use Web3 primitives?",
            "answer": "Decentralized Science (DeSci) is a movement that aims to build public infrastructure for scientific research using Web3 technologies. It addresses issues in traditional science (TradSci) such as centralized funding, data siloization, and the 'valley of death' between research and commercialization.\n\nDeSci uses several Web3 primitives:\n1. **DAOs (Decentralized Autonomous Organizations)**: For community-driven funding and peer review (e.g., VitaDAO for longevity research).\n2. **IP-NFTs (Intellectual Property NFTs)**: To represent ownership of research data and IP, allowing researchers to fundraise by selling fractions of their IP.\n3. **Decentralized Storage (IPFS/Filecoin)**: To ensure research data is permanent, accessible, and censorship-resistant.",
            "diagram": "graph TD\n    Researcher[Researcher]\n    IPNFT[IP-NFT]\n    DAO[DeSci DAO]\n    Funders[Community Funders]\n    \n    Researcher -->|Creates| IPNFT\n    IPNFT -->|Funded By| DAO\n    Funders -->|Pool Capital In| DAO\n    DAO -->|Grants to| Researcher\n    \n    style IPNFT fill:#ccf,stroke:#333"
        },
        {
            "id": "web3-86",
            "question": "Explain the 'veToken' (Vote-Escrowed) model used in Tokenomics.",
            "answer": "The Vote-Escrowed (ve) model, popularized by Curve Finance (veCRV), is a tokenomics design where users lock their native tokens for a specified period (ranging from a week to 4 years) in exchange for non-transferable 'veTokens'. These veTokens grant voting power and a share of protocol revenue.\n\nThe key feature is that voting power and rewards are proportional to the lock duration. A user locking 100 tokens for 4 years gets more veTokens (and thus more influence) than a user locking 100 tokens for 1 year. This aligns long-term incentives, as holders are committed to the protocol's success. It also reduces liquid supply, creating positive price pressure if demand remains constant.",
            "diagram": "graph LR\n    Token[Native Token]\n    Lock[Lock Contract]\n    veToken[veToken]\n    Benefits[Voting Power + Fees]\n    \n    Token -->|Lock for Time T| Lock\n    Lock -->|Issues| veToken\n    veToken -->|Grants| Benefits\n    \n    style veToken fill:#ffd,stroke:#333"
        },
        {
            "id": "web3-87",
            "question": "Compare Groth16 and PLONK in the context of Zero-Knowledge Proofs.",
            "answer": "Groth16 and PLONK are two prominent Zero-Knowledge Succinct Non-Interactive Arguments of Knowledge (zk-SNARKs) systems, each with different trade-offs regarding trusted setups and efficiency.\n\n**Groth16**:\n- **Trusted Setup**: Requires a per-circuit trusted setup (ceremony). If the circuit changes, a new ceremony is needed.\n- **Proof Size**: Extremely small (constant size, ~128 bytes).\n- **Verification**: Very fast (constant time).\n- **Use Case**: Tornado Cash, Zcash (where circuits are static).\n\n**PLONK**:\n- **Trusted Setup**: Requires a universal trusted setup. Once done, it can be used for any circuit up to a certain size.\n- **Proof Size**: Slightly larger than Groth16 but still small.\n- **Verification**: Fast, but slightly slower than Groth16.\n- **Use Case**: ZK-Rollups (Starknet, zkSync) where flexibility is needed for various smart contract interactions.",
            "diagram": "graph TD\n    subgraph Groth16\n        S1[Per-Circuit Setup] --> P1[Small Proof] --> V1[Fast Verification]\n    end\n    subgraph PLONK\n        S2[Universal Setup] --> P2[Medium Proof] --> V2[Fast Verification]\n    end\n    \n    style Groth16 fill:#eef,stroke:#333\n    style PLONK fill:#fee,stroke:#333"
        },
        {
            "id": "web3-88",
            "question": "How does Content Addressing work in IPFS?",
            "answer": "In traditional web architecture (HTTP), location addressing is used: you find content by *where* it is hosted (e.g., `server.com/image.jpg`). If the server goes down, the content is lost.\n\nIPFS (InterPlanetary File System) uses **Content Addressing**. Content is identified by *what* it is, based on its cryptographic hash. When a file is added to IPFS, it is broken into blocks, and each block is hashed. These hashes are combined to create a unique Content Identifier (CID). \n\nIf you want to retrieve a file, you request it by its CID. IPFS uses a Distributed Hash Table (DHT) to find nodes that have the data corresponding to that CID. This ensures data integrity (changing the file changes the CID) and enables peer-to-peer distribution.",
            "diagram": "graph LR\n    HTTP[HTTP: Location Based] -->|Points To| Server[Specific Server]\n    IPFS[IPFS: Content Based] -->|Points To| Hash[Cryptographic Hash/CID]\n    \n    Hash -->|Can be served by| Node1[Node 1]\n    Hash -->|Can be served by| Node2[Node 2]\n    Hash -->|Can be served by| Node3[Node 3]\n    \n    style IPFS fill:#acf,stroke:#333"
        },
        {
            "id": "web3-89",
            "question": "Describe a Flash Loan Governance Attack.",
            "answer": "A Flash Loan Governance Attack occurs when an attacker uses a flash loan to borrow a large amount of a protocol's governance tokens, uses those tokens to vote on a proposal that benefits the attacker (or harms the protocol), and then repays the flash loan all within a single transaction.\n\nSince the attack happens in one transaction, the attacker doesn't need to risk their own capital to acquire the tokens. Protocols that allow instant voting power based on current balance without time-locking or checkpointing are vulnerable.\n\n**Example**: Attacker borrows $10M in governance tokens -> Votes to pass a proposal to transfer protocol treasury to attacker -> Executes proposal -> Repays $10M loan + fee -> Keeps the treasury funds.",
            "diagram": "sequenceDiagram\n    autonumber\n    Attacker->>Lender: Take Flash Loan (Gov Tokens)\n    Attacker->>GovContract: Cast Vote with borrowed tokens\n    GovContract->>GovContract: Proposal Passes\n    Attacker->>GovContract: Execute Proposal (Drain Funds)\n    Attacker->>Lender: Repay Flash Loan\n    Note over Attacker: Profit retained"
        },
        {
            "id": "web3-90",
            "question": "How can privacy be maintained on a public blockchain while complying with regulations?",
            "answer": "Maintaining privacy on public blockchains while complying with regulations (like AML/KYC) is a major challenge. Technologies like Zero-Knowledge Proofs (ZKPs) offer a solution by allowing users to prove facts about their data without revealing the data itself.\n\n**Solutions include**:\n1. **Viewing Keys**: Private by default (like Monero or Aztec), but users can share a 'viewing key' with regulators to prove compliance and report taxes.\n2. **Proof of Innocence / Non-Sanction**: Using ZKPs, a user can prove that the funds they are withdrawing did not originate from a sanctioned or flagged address list (like the OFAC list), without revealing their specific deposit transaction.\n3. **ZK-KYC**: A user completes KYC with a trusted provider, who issues a ZK-proof. The user can then use this proof to interact with DeFi protocols, proving they are KYC'd without revealing their identity on-chain.",
            "diagram": "graph LR\n    User[User]\n    ZKProof[ZK Compliance Proof]\n    Protocol[DeFi Protocol]\n    Regulator[Regulator]\n    \n    User -->|Generates| ZKProof\n    ZKProof -->|Validates| Protocol\n    User -.->|Provides Viewing Key| Regulator\n    \n    style ZKProof fill:#dfd,stroke:#333"
        }
    ]

    # Append new questions
    existing_ids = [q["id"] for q in web3_domain["interviewVault"]]
    
    added_count = 0
    for q in batch9_questions:
        if q["id"] not in existing_ids:
            web3_domain["interviewVault"].append(q)
            added_count += 1

    # Save the updated data
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    print(f"Successfully added {added_count} questions. Total questions now: {len(web3_domain['interviewVault'])}")

if __name__ == "__main__":
    inject_batch9()
