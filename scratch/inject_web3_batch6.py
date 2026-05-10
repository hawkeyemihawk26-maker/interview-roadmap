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

batch6 = [
    {
        "id": "web3-51",
        "question": "How do DEX Aggregators (like 1inch) optimize trade execution across multiple liquidity pools? Discuss pathfinding algorithms.",
        "difficulty": "Hard",
        "level": "advanced",
        "tags": ["#DEX", "#DeFi", "#Liquidity"],
        "answer": "DEX Aggregators scan multiple decentralized exchanges (DEXs) to find the best possible price for a user's trade, minimizing slippage and gas costs.\\n\\n### Mechanisms:\\n1. **Order Splitting**: A large order is split across multiple DEXs (e.g., 60% on Uniswap, 40% on Sushiswap) to avoid moving the price too much on a single pool.\\n2. **Multi-hop Routing**: If a direct trading pair (e.g., Token A to Token B) has low liquidity, the aggregator might route through an intermediary token (Token A -> ETH -> Token B) to get a better rate.\\n\\n### Pathfinding Algorithms:\\nAggregators use modified versions of algorithms like **Dijkstra's** or custom heuristics (like 1inch's Pathfinder) to compute the most efficient route in real-time, considering liquidity depth and gas fees across dozens of protocols.",
        "diagram": """graph TD
    User[User Order: 100 ETH to DAI] --> Aggregator[DEX Aggregator]
    Aggregator -->|Route 1: 40%| Uni[Uniswap V3]
    Aggregator -->|Route 2: 40%| Curve[Curve Finance]
    Aggregator -->|Route 3: 20%| Sushi[Sushiswap]
    Uni & Curve & Sushi -->|Aggregate| Output[Best DAI Return]
    style Aggregator fill:#f9f,stroke:#333"""
    },
    {
        "id": "web3-52",
        "question": "Explain how a Flash Loan Attack works. Walk through a conceptual example of using a flash loan to manipulate an oracle.",
        "difficulty": "Hard",
        "level": "advanced",
        "tags": ["#DeFi", "#Security", "#FlashLoans"],
        "answer": "A Flash Loan attack exploits the ability to borrow massive amounts of capital without collateral, provided the funds are returned within the same transaction. If the transaction fails or funds aren't returned, the entire execution is reverted.\\n\\n### Example (Oracle Manipulation):\\n1. **Borrow**: Attack borrows $10M in stablecoins via a flash loan.\\n2. **Manipulate**: The attacker swaps the $10M for a low-liquidity asset on a DEX. This drastically inflates the price of that asset on that specific DEX.\\n3. **Exploit**: A lending protocol uses that DEX as its sole price oracle. The attacker deposits a small amount of the inflated asset and borrows a massive amount of other valuable tokens against it.\\n4. **Repay**: The attacker pays back the $10M flash loan and pockets the remaining stolen tokens.",
        "diagram": """sequenceDiagram
    participant Attacker
    participant FL as Flash Loan Provider
    participant DEX as Liquidity Pool
    participant Lending as Lending Protocol
    
    Attacker->>FL: Borrow $10M (No Collateral)
    Attacker->>DEX: Dump $10M to inflate Asset X price
    Attacker->>Lending: Deposit Asset X (now valued at $20M)
    Attacker->>Lending: Borrow $15M of ETH
    Attacker->>FL: Repay $10M + Fee
    Note over Attacker: Profit: $5M ETH minus fees"""
    },
    {
        "id": "web3-53",
        "question": "What are the common attack vectors in DAO Governance? How can 'Governance Takeover' or 'Flash Loan Governance' be prevented?",
        "difficulty": "Hard",
        "level": "advanced",
        "tags": ["#DAO", "#Governance", "#Security"],
        "answer": "DAO governance is vulnerable to manipulation because voting power is usually tied to token ownership.\\n\\n### Attack Vectors:\\n1. **Governance Takeover**: An attacker acquires a majority of voting tokens to pass a malicious proposal (e.g., transferring the DAO's treasury to their own address).\\n2. **Flash Loan Governance**: An attacker uses a flash loan to borrow a massive amount of tokens, votes on a proposal in the same block, and returns the tokens. This allows them to pass proposals without risking their own capital.\\n\\n### Prevention:\\n- **Timelocks**: Forcing a delay between a proposal passing and its execution, allowing users to exit if they disagree.\\n- **Snapshot Voting**: Recording voting power at a specific block in the past, neutralizing flash loans taken after that block.",
        "diagram": """graph TD
    Attacker[Attacker] -->|Flash Loan| Tokens[Borrow 1M Governance Tokens]
    Tokens -->|Vote| Proposal[Malicious Proposal]
    Proposal -->|Passes| Treasury[Drain DAO Treasury]
    Tokens -->|Return| Lender[Flash Loan Provider]
    style Proposal fill:#f99,stroke:#333
    style Treasury fill:#f99,stroke:#333"""
    },
    {
        "id": "web3-54",
        "question": "Compare Liquid Staking (e.g., Lido) with traditional staking. What are the benefits and systemic risks of Liquid Staking Derivatives (LSDs)?",
        "difficulty": "Medium",
        "level": "advanced",
        "tags": ["#Staking", "#LSD", "#Ethereum"],
        "answer": "Staking secures the network but locks up capital. Liquid Staking solves this liquidity problem.\\n\\n### Traditional Staking:\\n- **Lock-up**: Tokens are locked in the consensus layer and cannot be used.\\n- **Illiquidity**: High opportunity cost during market volatility.\\n\\n### Liquid Staking (LSDs):\\n- **Mechanism**: You deposit ETH with a protocol like Lido, and they issue you a derivative token (stETH) representing your claim on the staked ETH plus rewards.\\n- **Use in DeFi**: stETH can be lent, borrowed against, or traded while still earning staking rewards.\\n\\n### Systemic Risks:\\n- **Centralization**: If one LSD protocol controls too much staked ETH, it poses a censorship risk to Ethereum.\\n- **De-pegging**: If the derivative token loses its peg to the underlying asset, it can trigger liquidations across DeFi.",
        "diagram": """graph LR
    User[User] -->|1 ETH| Lido[Lido Protocol]
    Lido -->|Stake| Beacon[Ethereum Beacon Chain]
    Lido -->|Issue| stETH[stETH Derivative]
    stETH -->|Use in| DeFi[DeFi Ecosystem]
    style Lido fill:#bbf,stroke:#333
    style stETH fill:#ff9,stroke:#333"""
    },
    {
        "id": "web3-55",
        "question": "How does Multi-Party Computation (MPC) enhance wallet security compared to traditional Multi-Sig wallets?",
        "difficulty": "Hard",
        "level": "advanced",
        "tags": ["#Wallets", "#MPC", "#Security"],
        "answer": "Both MPC and Multi-Sig eliminate single points of failure by requiring multiple parties to authorize a transaction, but they operate at different layers.\\n\\n### Multi-Sig (On-Chain):\\n- Requires a smart contract on-chain.\\n- Multiple private keys sign the transaction independently.\\n- High gas costs (multiple signatures verified on-chain) and reveals the signers' addresses.\\n\\n### MPC (Off-Chain):\\n- Operates at the cryptographic layer (no smart contract needed on-chain).\\n- A single private key is mathematically split into 'shares' distributed among parties.\\n- Parties interact off-chain to generate a single standard signature.\\n- Lower gas costs (looks like a normal transaction) and preserves privacy of the signers.",
        "diagram": """graph TD
    subgraph Multi-Sig (On-Chain)
    Key1[Key 1] & Key2[Key 2] & Key3[Key 3] -->|Send Signatures| SC[Smart Contract]
    SC -->|Verify & Execute| Tx1[Transaction]
    end
    subgraph MPC (Off-Chain)
    Share1[Share 1] & Share2[Share 2] & Share3[Share 3] -->|Compute Off-Chain| SingleKey[Single Signature]
    SingleKey -->|Execute| Tx2[Standard Transaction]
    end
    style SC fill:#f9f,stroke:#333
    style SingleKey fill:#9f9,stroke:#333"""
    },
    {
        "id": "web3-56",
        "question": "Explain the difference between Fiat-backed, Over-collateralized, and Algorithmic stablecoins. Use examples for each.",
        "difficulty": "Medium",
        "level": "advanced",
        "tags": ["#Stablecoins", "#DeFi", "#Economics"],
        "answer": "Stablecoins maintain a peg to a target value (usually $1 USD) using different stabilization mechanisms.\\n\\n### 1. Fiat-Backed:\\n- **Mechanism**: Backed 1:1 by real fiat currency held in bank accounts.\\n- **Pros/Cons**: Highly stable but centralized and subject to regulatory risk.\\n- **Examples**: USDC, USDT.\\n\\n### 2. Over-Collateralized (Crypto-Backed):\\n- **Mechanism**: Backed by crypto assets worth more than the issued stablecoins (e.g., $150 of ETH to mint $100 of stablecoin).\\n- **Pros/Cons**: Decentralized but capital inefficient.\\n- **Examples**: DAI.\\n\\n### 3. Algorithmic:\\n- **Mechanism**: Uses algorithms to control supply. Often paired with a volatile token to absorb volatility.\\n- **Pros/Cons**: Highly capital efficient but prone to 'death spirals' if confidence is lost.\\n- **Examples**: UST (Failed).",
        "diagram": """graph TD
    Style USDC fill:#bbf,stroke:#333
    Style DAI fill:#ff9,stroke:#333
    Style UST fill:#f99,stroke:#333
    
    USDC[Fiat-Backed: USDC] -->|Regulated| Banks[Off-chain Bank Reserves]
    DAI[Over-Collateralized: DAI] -->|Smart Contracts| Crypto[On-chain Crypto Vaults]
    UST[Algorithmic: UST] -->|Algorithm| LUNA[Burn/Mint Mechanics]"""
    },
    {
        "id": "web3-57",
        "question": "How does The Graph protocol index blockchain data? What is the role of Curators, Indexers, and Delegators?",
        "difficulty": "Medium",
        "level": "advanced",
        "tags": ["#Indexing", "#TheGraph", "#Infrastructure"],
        "answer": "Querying blockchain data directly is slow and inefficient. The Graph is a decentralized protocol for indexing and querying blockchain data using GraphQL.\\n\\n### Roles in the Ecosystem:\\n1. **Indexers**: Node operators who stake GRT tokens and provide indexing and query processing services. They earn query fees and indexing rewards.\\n2. **Curators**: Subgraph developers or users who signal to Indexers which subgraphs are high-quality and should be indexed (by staking GRT on them).\\n3. **Delegators**: Individuals who want to secure the network but don't want to run a node. They delegate their GRT to existing Indexers and earn a portion of their rewards.",
        "diagram": """graph TD
    Chain[Blockchain Data] -->|Manifest| Subgraph[Subgraph]
    Indexer[Indexer Node] -->|Indexes| Subgraph
    Curator[Curator] -->|Signals| Subgraph
    Delegator[Delegator] -->|Stakes GRT on| Indexer
    App[dApp Frontend] -->|Queries| Indexer
    style Subgraph fill:#ff9,stroke:#333"""
    },
    {
        "id": "web3-58",
        "question": "What is the 'Fat Protocol' thesis, and how does it apply to Web3 value capture compared to Web2?",
        "difficulty": "Medium",
        "level": "advanced",
        "tags": ["#Web3", "#Economics", "#Protocols"],
        "answer": "The 'Fat Protocol' thesis (popularized by Joel Monegro) argues that the value distribution in Web3 is the inverse of Web2.\\n\\n### Web2 (Thin Protocols):\\n- Value is captured at the **application layer** (Google, Facebook) due to proprietary data moats.\\n- The underlying protocols (TCP/IP, HTTP) are open-source and capture no value directly.\\n\\n### Web3 (Fat Protocols):\\n- Value is captured at the **protocol layer** (Ethereum, Bitcoin) because they have a shared data layer and native tokens.\\n- Applications built on top share success but the protocol token appreciates as the network grows, capturing the bulk of the value.",
        "diagram": """graph TD
    subgraph Web2
    AppWeb2[Applications: Google, FB] ---|High Value| ProtocolWeb2[Protocols: HTTP, TCP/IP]
    end
    subgraph Web3
    AppWeb3[Applications: Uniswap, OpenSea] ---|Low Value| ProtocolWeb3[Protocols: Ethereum, Solana]
    end
    style AppWeb2 fill:#f99,stroke:#333
    style ProtocolWeb3 fill:#9f9,stroke:#333"""
    },
    {
        "id": "web3-59",
        "question": "Describe the mechanism of EIP-1559 and its impact on Ethereum's tokenomics (inflation vs. deflation).",
        "difficulty": "Medium",
        "level": "advanced",
        "tags": ["#Ethereum", "#Tokenomics", "#EIP1559"],
        "answer": "EIP-1559 redesigned Ethereum's fee market to make transaction fees more predictable and align tokenomics with network usage.\\n\\n### Mechanism:\\n- **Base Fee**: A minimum fee required for a transaction to be included in a block. This fee is **burned** (destroyed), removing ETH from circulation.\\n- **Priority Fee (Tip)**: An optional tip paid directly to validators to incentivize faster inclusion.\\n\\n### Impact on Tokenomics:\\nWhen network usage is high, the Base Fee rises and more ETH is burned. If the amount of ETH burned exceeds the ETH issued to validators (block rewards), Ethereum becomes **deflationary** (the total supply decreases).",
        "diagram": """graph LR
    User[User Transaction] -->|Pays| TotalFee[Total Fee]
    TotalFee -->|Base Fee| Burn[Burned: Removed from Supply]
    TotalFee -->|Tip| Validator[Validator Reward]
    style Burn fill:#f99,stroke:#333
    style Validator fill:#9f9,stroke:#333"""
    },
    {
        "id": "web3-60",
        "question": "What are 'Soulbound Tokens' (SBTs), and how do they differ from standard NFTs? Discuss use cases like credentialing.",
        "difficulty": "Easy",
        "level": "advanced",
        "tags": ["#NFTs", "#SBT", "#Identity"],
        "answer": "Soulbound Tokens (SBTs) are non-transferable NFTs that represent a person's identity, credentials, or affiliations in Web3.\\n\\n### Differences from NFTs:\\n- **Non-Transferable**: Once issued to a wallet ('Soul'), standard SBTs cannot be sold or transferred to another wallet.\\n- **Revocable**: The issuer can revoke the token if necessary (e.g., a revoked license).\\n\\n### Use Cases:\\n- **Education**: Universities issuing degrees as SBTs.\\n- **Reputation**: DAOs tracking contribution history or voting power based on earned SBTs.\\n- **KYC**: Proof of identity without revealing sensitive data.",
        "diagram": """graph TD
    Issuer[University / DAO] -->|Mints SBT| Soul[User Wallet/Soul]
    Soul -->|Attempt Transfer| Blocked[Forbidden: Cannot Transfer]
    style Soul fill:#f9f,stroke:#333
    style Blocked fill:#f99,stroke:#333"""
    }
]

vault.extend(batch6)

with open(filepath, "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

print(f"Successfully added {len(batch6)} questions. Total questions now: {len(vault)}")
