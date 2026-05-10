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

batch8 = [
    {
        "id": "web3-71",
        "question": "Explain the concept of Impermanent Loss in Automated Market Makers (AMMs). How do protocols like Uniswap V3 mitigate this?",
        "difficulty": "Hard",
        "level": "advanced",
        "tags": ["#DeFi", "#AMM", "#Liquidity"],
        "answer": "Impermanent Loss (IL) occurs when the price ratio of the assets you supplied to a liquidity pool changes compared to when you deposited them.\\n\\n### Mechanism:\\n- If one asset increases in value, arbitrageurs will buy it from the pool at a discount until the pool price matches the market price.\\n- As a result, the pool ends up with more of the less valuable asset and less of the more valuable asset.\\n- It is called 'impermanent' because if the price ratio returns to what it was at deposit, the loss disappears. If you withdraw before that, the loss becomes permanent.\\n\\n### Uniswap V3 Mitigation:\\nUniswap V3 introduces **Concentrated Liquidity**, allowing LPs to provide liquidity within specific price ranges. This increases capital efficiency and allows LPs to earn higher fees to offset potential impermanent loss.",
        "diagram": """graph TD
    User[User Deposits 1 ETH and 100 DAI] --> Pool[Liquidity Pool]
    Market[ETH Price Doubles] --> Arb[Arbitrageurs buy cheap ETH from Pool]
    Pool --> Result[Pool now has 0.7 ETH and 140 DAI]
    User -->|Withdraws| Loss[Value is less than holding 1 ETH and 100 DAI]
    style Loss fill:#f99,stroke:#333"""
    },
    {
        "id": "web3-72",
        "question": "What is a 'Sandwich Attack' in DeFi, and how can users or protocols protect against it?",
        "difficulty": "Hard",
        "level": "advanced",
        "tags": ["#MEV", "#DeFi", "#Security"],
        "answer": "A Sandwich Attack is a prominent form of front-running in DeFi, targeting users trading on Automated Market Makers (AMMs).\\n\\n### How it works:\\n1. **Spotting**: An MEV bot spots a large pending buy order in the public mempool.\\n2. **Front-run**: The bot places a buy order with higher gas fees to execute *before* the user's transaction, pushing the asset price up.\\n3. **User Tx**: The user's transaction executes at a higher price than expected (incurring slippage).\\n4. **Back-run**: The bot immediately places a sell order *after* the user's transaction to pocket the profit.\\n\\n### Protection:\\n- **Low Slippage Tolerance**: Setting a low maximum slippage in the DEX UI.\\n- **Private Mempools**: Using services like Flashbots Protect to send transactions directly to miners/validators, bypassing the public mempool.",
        "diagram": """sequenceDiagram
    participant User
    participant Mempool
    participant Bot as MEV Bot
    participant DEX
    
    User->>Mempool: Pending Buy Order (Asset X)
    Bot->>Mempool: Spots User Order
    Bot->>DEX: Buy Asset X (High Gas) - Price goes UP
    User->>DEX: Buy Asset X (Slippage hit) - Price goes HIGHER
    Bot->>DEX: Sell Asset X - Bot takes profit"""
    },
    {
        "id": "web3-73",
        "question": "Describe the ERC-4626 standard. Why was it created, and what problem does it solve for yield-bearing vaults?",
        "difficulty": "Hard",
        "level": "advanced",
        "tags": ["#Standards", "#DeFi", "#Yield"],
        "answer": "ERC-4626 is the **Tokenized Vault Standard**, a standard for yield-bearing vaults optimized for ERC-20 tokens.\\n\\n### The Problem Before ERC-4626:\\nEvery yield protocol (Yearn, Compound, Aave) had its own custom implementation for depositing assets and minting yield-bearing shares. This required aggregators and frontends to write custom integration code for every single protocol.\\n\\n### The Solution:\\nERC-4626 standardizes the API for these vaults. It defines standard methods for:\\n- Depositing an underlying asset and receiving shares.\\n- Withdrawing shares and receiving the underlying asset.\\n- Querying the total assets managed by the vault.\\n\\nThis standard makes it extremely easy to build aggregators that interact with dozens of different yield protocols out-of-the-box.",
        "diagram": """graph LR
    User[User] -->|Deposit Asset| Vault[ERC-4626 Vault]
    Vault -->|Mints| Shares[Yield-Bearing Shares]
    Vault -->|Deploys to| Strategy[Yield Strategy]
    style Vault fill:#9f9,stroke:#333"""
    },
    {
        "id": "web3-74",
        "question": "How does LayerZero achieve omnichain interoperability without a central relayer or bridge?",
        "difficulty": "Hard",
        "level": "advanced",
        "tags": ["#Interoperability", "#LayerZero", "#CrossChain"],
        "answer": "LayerZero is an omnichain interoperability protocol that enables cross-chain messaging without relying on a centralized intermediary.\\n\\n### Mechanism:\\n- **Endpoints**: LayerZero deploys smart contract endpoints on supported chains.\\n- **Oracles and Relayers**: It splits the responsibility of cross-chain message verification between two independent entities:\\n  1. **Oracle**: Streams the block header from the source chain to the destination chain.\\n  2. **Relayer**: Streams the transaction proof (Merkle proof) from the source chain to the destination chain.\\n- **Verification**: The destination chain endpoint verifies that the proof provided by the Relayer matches the block header provided by the Oracle. Since they are independent, as long as they don't collude, the system is secure.",
        "diagram": """graph TD
    EndpointA[Chain A Endpoint] -->|Block Header| Oracle[Oracle]
    EndpointA -->|Tx Proof| Relayer[Relayer]
    Oracle -->|Deliver| EndpointB[Chain B Endpoint]
    Relayer -->|Deliver| EndpointB
    EndpointB -->|Verify Match| Execute[Execute Message]
    style Oracle fill:#ff9,stroke:#333
    style Relayer fill:#ff9,stroke:#333"""
    },
    {
        "id": "web3-75",
        "question": "What are the conditions for 'Slashing' in Ethereum's Proof of Stake? What is the difference between slashing and inactivity penalties?",
        "difficulty": "Medium",
        "level": "advanced",
        "tags": ["#Ethereum", "#PoS", "#Consensus"],
        "answer": "Slashing and inactivity penalties are both mechanisms to secure Ethereum's Proof of Stake consensus, but they target different behaviors.\\n\\n### Slashing (For Malicious Behavior):\\n- **Conditions**: Triggered by provably malicious actions, such as double signing (signing two different blocks for the same slot) or surround voting (contradicting previous votes).\\n- **Consequences**: The validator loses a portion of their staked ETH (up to the full 32 ETH in severe cases) and is forcefully ejected from the validator set.\\n\\n### Inactivity Penalties (For Negligence):\\n- **Conditions**: Triggered when a validator goes offline and fails to attest to blocks.\\n- **Consequences**: The validator loses a small amount of ETH proportional to the time they are offline. This is not punitive but rather reflects missed rewards and network degradation.",
        "diagram": """graph TD
    subgraph Malicious
    DoubleSign[Double Signing] -->|Triggers| Slash[Slashing: Hard Loss + Ejection]
    end
    subgraph Negligent
    Offline[Validator Offline] -->|Triggers| Penalty[Inactivity Penalty: Slow leak of ETH]
    end
    style Slash fill:#f99,stroke:#333
    style Penalty fill:#ff9,stroke:#333"""
    },
    {
        "id": "web3-76",
        "question": "How do liquidations work in over-collateralized lending protocols like Aave or Compound?",
        "difficulty": "Medium",
        "level": "advanced",
        "tags": ["#DeFi", "#Lending", "#Liquidations"],
        "answer": "Over-collateralized lending protocols require users to deposit more value in collateral than they borrow. If the value of the collateral drops too low, the loan is liquidated to ensure the protocol remains solvent.\\n\\n### Mechanism:\\n1. **Health Factor**: Protocols calculate a 'Health Factor' for each loan. If it falls below 1.0 (collateral is not enough to cover the borrow threshold), the loan becomes eligible for liquidation.\\n2. **Liquidators**: Third-party bots monitor the blockchain for under-collateralized loans.\\n3. **Execution**: A liquidator pays off a portion of the borrower's debt. in return, they receive a portion of the borrower's collateral at a discount (the liquidation bonus), making it a profitable endeavor for the liquidator.",
        "diagram": """graph TD
    User[User: $150 ETH Collateral / $100 DAI Borrowed] -->|ETH Price Drops| Drop[Collateral falls to $110]
    Drop -->|Health Factor < 1.0| Liquidatable[Eligible for Liquidation]
    Liquidator[Liquidator Bot] -->|Pays $50 DAI Debt| Protocol[Lending Protocol]
    Protocol -->|Gives $55 ETH| Liquidator[Liquidator earns $5 profit]
    style Liquidatable fill:#f99,stroke:#333"""
    },
    {
        "id": "web3-77",
        "question": "What are 'Dark Forests' in Ethereum, and how does the mempool play a role in front-running?",
        "difficulty": "Medium",
        "level": "advanced",
        "tags": ["#MEV", "#Mempool", "#Security"],
        "answer": "'The Dark Forest' is a term popularized by Dan Robinson to describe the Ethereum mempool as a highly adversarial environment where predatory bots lurk to exploit profitable transactions.\\n\\n### The Role of the Mempool:\\n- The mempool is where pending transactions sit before being included in a block.\\n- Arbitrage and MEV bots constantly scan the public mempool for profitable opportunities (e.g., a user about to make a large trade that will move the price).\\n- If a bot finds an opportunity, it will broadcast a transaction with a higher gas fee (front-running) to ensure its transaction is executed before the user's transaction.",
        "diagram": """graph TD
    User[User Broadcasts Tx] --> Mempool[Public Mempool]
    Mempool -->|Scanned by| Bot[MEV Bot / Predator]
    Bot -->|Submits Front-run Tx with higher gas| Miner[Miner/Validator]
    Miner -->|Includes Bot Tx first| Block[New Block]
    style Mempool fill:#bbf,stroke:#333
    style Bot fill:#f99,stroke:#333"""
    },
    {
        "id": "web3-78",
        "question": "Explain the difference between 'On-Chain' and 'Off-Chain' Oracles. What are the pros and cons of using a centralized oracle vs a decentralized one like Chainlink?",
        "difficulty": "Medium",
        "level": "advanced",
        "tags": ["#Oracles", "#DeFi", "#Infrastructure"],
        "answer": "Oracles bring real-world data onto the blockchain.\\n\\n### On-Chain vs Off-Chain Oracles:\\n- **On-Chain Oracles**: Rely on data already on the blockchain (e.g., using a DEX pool as a price feed). Pros: Fully decentralized. Cons: Vulnerable to price manipulation via flash loans.\\n- **Off-Chain Oracles**: Fetch data from external APIs and push it on-chain.\\n\\n### Centralized vs Decentralized Oracles:\\n- **Centralized (e.g., custom server reading a CEX API)**: Pros: Fast, cheap. Cons: Single point of failure. If the API is down or malicious, the contract breaks.\\n- **Decentralized (e.g., Chainlink)**: Pros: Highly secure. Uses a network of nodes to aggregate data from multiple sources, removing single points of failure. Cons: Slower and costs more gas.",
        "diagram": """graph TD
    subgraph Centralized
    API[Single API] -->|Feeds| Node1[Single Node] -->|Push| SC1[Smart Contract]
    end
    subgraph Decentralized (Chainlink)
    Sources[Multiple APIs] --> Nodes[Network of Nodes] -->|Aggregate| SC2[Smart Contract]
    end
    style SC1 fill:#f99,stroke:#333
    style SC2 fill:#9f9,stroke:#333"""
    },
    {
        "id": "web3-79",
        "question": "What is the Ethereum Name Service (ENS), and how does it map human-readable names to Ethereum addresses?",
        "difficulty": "Easy",
        "level": "advanced",
        "tags": ["#ENS", "#Identity", "#Naming"],
        "answer": "ENS is a decentralized, extensible naming system based on the Ethereum blockchain. It acts like the DNS (Domain Name System) for Web3, mapping human-readable names (like `alice.eth`) to machine-readable identifiers (like Ethereum addresses, content hashes, and metadata).\\n\\n### Architecture:\\n1. **Registry**: A single smart contract that maintains a list of all domains and subdomains. It stores who owns the domain and who the **Resolver** is.\\n2. **Resolver**: The contract that actually performs the translation from name to address. When you look up a name, the registry points you to the resolver, and the resolver returns the address.",
        "diagram": """graph LR
    User[User looks up alice.eth] --> Registry[ENS Registry]
    Registry -->|Points to| Resolver[Resolver Contract]
    Resolver -->|Returns| Address[0x71C...897]
    style Registry fill:#ff9,stroke:#333
    style Resolver fill:#bbf,stroke:#333"""
    },
    {
        "id": "web3-80",
        "question": "Discuss the security implications of 'Re-entrancy' in smart contracts. How did the DAO hack use re-entrancy?",
        "difficulty": "Hard",
        "level": "advanced",
        "tags": ["#Security", "#History", "#Hacks"],
        "answer": "The DAO hack in 2016 is the most famous example of a Re-entrancy attack, resulting in the theft of 3.6M ETH and leading to the Ethereum hard fork (splitting into ETH and ETC).\\n\\n### The DAO Hack Mechanism:\\n1. The DAO smart contract had a function to allow users to withdraw their ETH.\\n2. The contract would send the ETH to the user first, and *only then* update the user's balance to zero.\\n3. The attacker created a contract with a fallback function that called the withdraw function again when it received the ETH.\\n4. Because the balance wasn't updated yet, the contract kept sending ETH recursively until the DAO's funds were drained.",
        "diagram": """sequenceDiagram
    participant DAO as The DAO Contract
    participant Hacker as Attacker Contract
    
    Hacker->>DAO: Withdraw (First Call)
    DAO->>Hacker: Transfer ETH
    Note over Hacker: Fallback triggers recursive call
    Hacker->>DAO: Withdraw (Re-entered)
    DAO->>Hacker: Transfer ETH again
    Note over DAO: Balance is never updated during loop!"""
    }
]

vault.extend(batch8)

with open(filepath, "r+", encoding="utf-8") as f:
    f.seek(0)
    json.dump(data, f, indent=2, ensure_ascii=False)
    f.truncate()

print(f"Successfully added {len(batch8)} questions. Total questions now: {len(vault)}")
