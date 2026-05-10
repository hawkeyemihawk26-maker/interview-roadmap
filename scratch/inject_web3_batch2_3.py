import json
import os

file_path = r"c:\projects\roadmap\src\data\roadmap-data.json"

if not os.path.exists(file_path):
    print(f"File not found: {file_path}")
    exit(1)

batch2_3 = [
    {
        "id": "web3-11",
        "question": "What is Account Abstraction (ERC-4337) and how does it improve UX?",
        "difficulty": "Hard",
        "level": "advanced",
        "tags": ["#ERC4337", "#UX", "#SMART-ACCOUNTS"],
        "answer": "Account Abstraction (ERC-4337) turns user wallets into smart contracts. Traditionally, Ethereum has two types of accounts: Externally Owned Accounts (EOAs) controlled by private keys, and Contract Accounts. Account Abstraction merges them, allowing users to use smart contracts as their primary accounts.\n\nThis enables features like:\n1. **Gasless transactions** (sponsored by dApps).\n2. **Session keys** (no need to sign every transaction in a game).\n3. **Social recovery** (recovering account without seed phrase).\n4. **Multi-signature** security built-in.",
        "diagram": "graph TD\n    subgraph \"Traditional (EOA)\"\n        User -->|Private Key| EOA[EOA Account]\n        EOA -->|Transaction| EVM[EVM]\n    end\n    subgraph \"Account Abstraction (ERC-4337)\"\n        User2[User] -->|Signature| AA[Smart Account]\n        AA -->|UserOp| Bundler[Bundler]\n        Bundler -->|Execute| Paymaster[Paymaster / Gas Sponsor]\n        Paymaster -->|Execute| EVM2[EVM]\n    end"
    },
    {
        "id": "web3-12",
        "question": "How do Merkle Trees enable Simplified Payment Verification (SPV) in Bitcoin?",
        "difficulty": "Medium",
        "level": "advanced",
        "tags": ["#MERKLE-TREE", "#BITCOIN", "#SPV"],
        "answer": "Merkle Trees allow a node to verify if a transaction is included in a block without downloading the entire block. In SPV, light nodes only download block headers (which contain the Merkle Root) instead of the full block data.\n\nTo verify a transaction, the light node requests a **Merkle Proof** (a branch of hashes) from a full node. By hashing the transaction with the proof, it can check if the result matches the Merkle Root in the header.",
        "diagram": "graph TD\n    Root[Merkle Root] --> H12[Hash 1-2]\n    Root --> H34[Hash 3-4]\n    H12 --> H1[Hash 1]\n    H12 --> H2[Hash 2]\n    H34 --> H3[Hash 3]\n    H34 --> H4[Hash 4]\n    H1 --> Tx1[Tx 1]\n    H2 --> Tx2[Tx 2]\n    H3 --> Tx3[Tx 3]\n    H4 --> Tx4[Tx 4]\n    style Tx3 fill:#f9f,stroke:#333,stroke-width:2px\n    style H4 fill:#bbf,stroke:#333,stroke-width:2px\n    style H12 fill:#bbf,stroke:#333,stroke-width:2px"
    },
    {
        "id": "web3-13",
        "question": "What are common Gas Optimization techniques in Solidity?",
        "difficulty": "Medium",
        "level": "advanced",
        "tags": ["#SOLIDITY", "#GAS", "#OPTIMIZATION"],
        "answer": "Gas optimization is crucial in Solidity to reduce transaction costs. Key techniques include:\n\n1. **Variable Packing**: Storing smaller uints together (e.g., `uint128`, `uint128`) so they fit in a single 32-byte storage slot.\n2. **Memory vs Storage**: Use `memory` for temporary arrays and structs instead of reading/writing to `storage` (SSTORE/SLOAD are expensive).\n3. **Calldata**: Use `calldata` for read-only function arguments in external functions.\n4. **Immutable & Constant**: Use `immutable` and `constant` for values that don't change.\n5. **Custom Errors**: Use `revert CustomError()` instead of `require(condition, \"long string\")` to save gas on deployment and execution.",
        "diagram": "graph TD\n    subgraph \"Storage Slot (32 Bytes)\"\n        S1[uint128 a - 16B] --> Slot1[Slot 0]\n        S2[uint128 b - 16B] --> Slot1\n        S3[uint256 c - 32B] --> Slot2[Slot 1]\n    end\n    subgraph \"Unpacked (Wasteful)\"\n        U1[uint128 a] --> USlot1[Slot 0]\n        U2[uint128 b] --> USlot2[Slot 1]\n    end"
    },
    {
        "id": "web3-14",
        "question": "What is a Flash Loan and what are the associated security risks?",
        "difficulty": "Hard",
        "level": "advanced",
        "tags": ["#DEFI", "#FLASH-LOANS", "#SECURITY"],
        "answer": "A Flash Loan is a feature in DeFi (pioneered by Aave) where a user can borrow any amount of assets without collateral, provided that the borrowed amount plus a fee is returned **within the same transaction**.\n\nIf the borrower fails to repay the loan in the same transaction, the entire transaction is reverted, and no money leaves the pool.\n\n**Risks**:\nFlash loans are often used in **DeFi hacks** to manipulate markets. Attackers use massive capital to manipulate price oracles, drain liquidity pools, or exploit governance voting power temporarily.",
        "diagram": "graph TD\n    User -->|1. Request Loan| Pool[Lending Pool]\n    Pool -->|2. Send Funds| User\n    User -->|3. Arbitrage/Exploit| Protocol[Other Protocol]\n    User -->|4. Repay Loan + Fee| Pool\n    Pool -->|5. Verify & Commit| State[Blockchain State]\n    note[If Step 4 fails, all steps revert]"
    },
    {
        "id": "web3-15",
        "question": "Explain Reentrancy Attack and how to prevent it in Solidity.",
        "difficulty": "Medium",
        "level": "advanced",
        "tags": ["#SECURITY", "#SOLIDITY", "#REENTRANCY"],
        "answer": "A Reentrancy attack occurs when a contract calls an external contract before updating its state. The external contract can call back (re-enter) the original contract recursively, draining funds before the state updates.\n\n**Example**: The DAO hack.\n\n**Prevention**:\n1. **Checks-Effects-Interactions Pattern**: Always update state variables (effects) before making external calls (interactions).\n2. **Reentrancy Guard**: Use OpenZeppelin's `nonReentrant` modifier which uses a mutex lock.",
        "diagram": "graph TD\n    Target[Target Contract] -->|1. Call with Eth| Attacker[Attacker Contract]\n    Attacker -->|2. fallback() calls withdraw()| Target\n    Target -->|3. Checks balance (still >0)| Attacker\n    Target -->|4. Sends Eth again| Attacker\n    style Attacker fill:#f9f,stroke:#333,stroke-width:2px"
    },
    {
        "id": "web3-16",
        "question": "Compare ZK-Rollups and Optimistic Rollups.",
        "difficulty": "Hard",
        "level": "advanced",
        "tags": ["#L2", "#ROLLUPS", "#ZK", "#OPTIMISTIC"],
        "answer": "Both are Layer 2 scaling solutions that bundle transactions off-chain and post data to Layer 1 (Ethereum).\n\n**Optimistic Rollups**:\n- Assume transactions are valid by default.\n- Rely on a **Fraud Proof** window (usually 7 days) where anyone can challenge a transaction.\n- Slow withdrawal times.\n- Examples: Arbitrum, Optimism.\n\n**ZK-Rollups**:\n- Use **Validity Proofs** (Zero-Knowledge proofs like SNARKs/STARKs).\n- Every batch includes a cryptographic proof that the transactions are valid.\n- Instant withdrawals.\n- Computationally heavy to generate proofs.\n- Examples: zkSync, Starknet.",
        "diagram": "graph TD\n    subgraph \"Optimistic Rollup\"\n        OR_Tx[Transactions] --> OR_Batch[Batch]\n        OR_Batch -->|Assume Valid| L1_Opt[Layer 1]\n        L1_Opt -->|Fraud Proof Window| Challenge[Challenge Period]\n    end\n    subgraph \"ZK Rollup\"\n        ZK_Tx[Transactions] --> ZK_Batch[Batch]\n        ZK_Batch -->|Generate Proof| ZK_Prover[Prover]\n        ZK_Prover -->|Validity Proof| L1_ZK[Layer 1]\n        L1_ZK -->|Instant Finality| Valid[Valid State]\n    end"
    },
    {
        "id": "web3-17",
        "question": "What are the differences between ERC-20, ERC-721, and ERC-1155?",
        "difficulty": "Medium",
        "level": "basic",
        "tags": ["#STANDARDS", "#ERC20", "#ERC721", "#ERC1155"],
        "answer": "These are the most common token standards on Ethereum:\n\n1. **ERC-20**: **Fungible Tokens**. Every token is exactly the same as every other token (e.g., USDT, UNI, SHIB). Good for currencies.\n2. **ERC-721**: **Non-Fungible Tokens (NFTs)**. Every token has a unique ID and distinct properties (e.g., Bored Ape, CryptoPunks). Good for unique art/assets.\n3. **ERC-1155**: **Multi-Token Standard**. Can manage both fungible and non-fungible tokens in a single contract. Highly gas-efficient for games where you have both currencies and unique items.",
        "diagram": "graph TD\n    subgraph \"ERC-20 (Fungible)\"\n        TokenA[Token 1] === TokenB[Token 2]\n    end\n    subgraph \"ERC-721 (Non-Fungible)\"\n        NFT1[NFT #1] !== NFT2[NFT #2]\n    end\n    subgraph \"ERC-1155 (Multi-Token)\"\n        Contract --> Gold[Gold - Fungible]\n        Contract --> Sword[Sword #1 - NFT]\n        Contract --> Shield[Shield #2 - NFT]\n    end"
    },
    {
        "id": "web3-18",
        "question": "What is the EVM and what does it mean that it is a stack-based machine?",
        "difficulty": "Hard",
        "level": "advanced",
        "tags": ["#EVM", "#ARCHITECTURE"],
        "answer": "The EVM (Ethereum Virtual Machine) is the runtime environment for smart contracts in Ethereum. It is a quasi-Turing complete machine because execution is limited by gas.\n\nIt is a **stack-based** architecture, meaning all computation is performed on a data stack. The stack has a maximum size of 1024 elements, and each element is 256 bits (32 bytes). Operations take arguments from the top of the stack and push results back to the top.\n\nIt also has **Memory** (volatile, byte-array) and **Storage** (persistent, key-value map).",
        "diagram": "graph TD\n    subgraph \"EVM Architecture\"\n        Stack[Stack - max 1024]\n        Memory[Memory - Volatile]\n        Storage[Storage - Persistent]\n        Bytecode[Bytecode] -->|Execute| Stack\n        Stack <--> Memory\n        Stack <--> Storage\n    end"
    },
    {
        "id": "web3-19",
        "question": "What is Impermanent Loss in DeFi and how does it affect Liquidity Providers?",
        "difficulty": "Medium",
        "level": "advanced",
        "tags": ["#DEFI", "#AMM", "#IMPERMANENT-LOSS"],
        "answer": "Impermanent Loss occurs when a Liquidity Provider (LP) provides assets to an Automated Market Maker (AMM) pool, and the price of the deposited assets changes compared to when they were deposited.\n\nBecause AMMs maintain a constant product (like $x \\times y = k$), if one asset's price rises, arbitrageurs will buy it from the pool until the ratio matches the market. The LP ends up with more of the lower-value asset and less of the higher-value asset compared to simply holding them in a wallet.\n\nIt is called \"impermanent\" because the loss disappears if the price returns to the original deposit price.",
        "diagram": "graph TD\n    subgraph \"LP Deposit\"\n        D1[10 ETH @ $2000] --> Pool\n        D2[20000 DAI @ $1] --> Pool\n    end\n    subgraph \"Price Changes (ETH goes up)\"\n        Pool --> Arb[Arbitrageur buys ETH]\n        Pool --> NewState[LP has less ETH, more DAI]\n    end\n    subgraph \"Comparison\"\n        NewState -->|Value <| Hold[Value if just held in wallet]\n    end"
    },
    {
        "id": "web3-20",
        "question": "What is the Oracle Problem and how does Chainlink solve it?",
        "difficulty": "Medium",
        "level": "basic",
        "tags": ["#ORACLES", "#CHAINLINK", "#DATA"],
        "answer": "Blockchains are isolated systems; they cannot fetch data from the outside world (like web APIs or stock prices) because nodes need deterministic execution to reach consensus.\n\n**The Oracle Problem**: If a smart contract relies on a single external source for data (an oracle), that source becomes a single point of failure and centralization.\n\n**Chainlink Solution**: Chainlink is a **Decentralized Oracle Network (DON)**. It aggregates data from multiple independent nodes, which in turn fetch data from multiple independent APIs. The aggregated data is then pushed on-chain, ensuring high availability and tamper-resistance.",
        "diagram": "graph TD\n    subgraph \"Off-Chain Data\"\n        API1[Binance API] --> Node1[Chainlink Node 1]\n        API2[Coinbase API] --> Node2[Chainlink Node 2]\n        API3[Kraken API] --> Node3[Chainlink Node 3]\n    end\n    Node1 --> Aggregator[On-Chain Aggregator Contract]\n    Node2 --> Aggregator\n    Node3 --> Aggregator\n    Aggregator -->|Median Price| dApp[DeFi Smart Contract]"
    },
    {
        "id": "web3-21",
        "question": "How do Cross-Chain Bridges work (Lock/Mint vs Burn/Mint)?",
        "difficulty": "Hard",
        "level": "advanced",
        "tags": ["#BRIDGES", "#CROSS-CHAIN", "#INTEROPERABILITY"],
        "answer": "Bridges allow moving assets between different blockchains. Two main mechanisms are:\n\n1. **Lock and Mint**: To move assets from Chain A to Chain B, the asset is **locked** in a smart contract on Chain A. A wrapper token is then **minted** on Chain B. To move back, the wrapped token is burned on Chain B, and the original asset is unlocked on Chain A.\n2. **Burn and Mint**: Used for native assets that exist on both chains. The token is **burned** on Chain A, and a message is sent to Chain B to **mint** the equivalent amount of the native token on Chain B.\n\nBridges are high-risk targets because the locked assets on Chain A represent a massive honeypot.",
        "diagram": "graph TD\n    subgraph \"Chain A (Ethereum)\"\n        ETH[10 ETH] -->|Lock| ContractA[Bridge Contract]\n    end\n    ContractA -->|Relayer/Oracle Message| ContractB[Bridge Contract B]\n    subgraph \"Chain B (Polygon)\"\n        ContractB -->|Mint| wETH[10 wETH]\n    end"
    },
    {
        "id": "web3-22",
        "question": "Why is indexing needed in Web3 and what is The Graph?",
        "difficulty": "Medium",
        "level": "basic",
        "tags": ["#INDEXING", "#THE-GRAPH", "#DATA"],
        "answer": "Reading data directly from blockchain nodes is slow and difficult. For example, if you want to find all NFTs owned by a specific address, a standard node would have to scan every block from the beginning of time.\n\n**The Graph** is a decentralized indexing protocol. It allows developers to build and publish open APIs, called **subgraphs**, that specify what data to index from a blockchain and how to store it in a database.\n\ndApps can then query this indexed data using **GraphQL**, enabling fast and complex queries just like in traditional Web2 applications.",
        "diagram": "graph TD\n    Blockchain[Blockchain Blocks] -->|Events| Subgraph[The Graph Subgraph]\n    Subgraph -->|Index & Store| DB[(Database)]\n    dApp[Frontend/App] -->|GraphQL Query| DB\n    DB -->|Fast Response| dApp"
    },
    {
        "id": "web3-23",
        "question": "What is Slashing in Proof of Stake and why is it needed?",
        "difficulty": "Medium",
        "level": "advanced",
        "tags": ["#POS", "#CONSENSUS", "#SECURITY"],
        "answer": "In Proof of Stake (PoS), validators lock up (stake) native cryptocurrency as collateral to participate in consensus. If a validator acts maliciously or fails to perform their duties, they can be penalized.\n\n**Slashing** is the severe penalty where a portion or all of the validator's staked assets are permanently destroyed (burned) or confiscated. \n\nIt is needed to:\n1. Discourage malicious behavior (like signing two conflicting blocks, known as double signing).\n2. Punish prolonged downtime (though usually penalized less severely than active malice).\n3. Ensure validators have \"skin in the game\".",
        "diagram": "graph TD\n    Validator[Validator Node] -->|Double Signs Blocks| Network[Consensus Layer]\n    Network -->|Detects Malice| Slashing[Slashing Mechanism]\n    Slashing -->|Burns 32 ETH| Stake[Validator's Locked Stake]\n    style Slashing fill:#f9f,stroke:#333,stroke-width:2px"
    },
    {
        "id": "web3-24",
        "question": "What is the difference between Symmetric and Asymmetric Encryption in Blockchain?",
        "difficulty": "Easy",
        "level": "basic",
        "tags": ["#CRYPTOGRAPHY", "#ENCRYPTION"],
        "answer": "Encryption is used to secure data and identities in blockchain.\n\n1. **Symmetric Encryption**: Uses the **same key** for both encryption and decryption. Both parties must share the secret key. It is fast but key distribution is a challenge in public networks.\n2. **Asymmetric Encryption**: Uses a **pair of keys**: a Public Key and a Private Key. Data encrypted with the public key can only be decrypted with the corresponding private key. This is what enables blockchain wallets (Public Key = Address, Private Key = Password to sign transactions).",
        "diagram": "graph TD\n    subgraph \"Symmetric\"\n        Data1[Plain Text] -->|Key A| Enc1[Cipher Text]\n        Enc1 -->|Key A| Data1_D[Plain Text]\n    end\n    subgraph \"Asymmetric\"\n        Data2[Plain Text] -->|Public Key| Enc2[Cipher Text]\n        Enc2 -->|Private Key| Data2_D[Plain Text]\n    end"
    },
    {
        "id": "web3-25",
        "question": "How do Bloom Filters help in searching for events in Ethereum?",
        "difficulty": "Hard",
        "level": "advanced",
        "tags": ["#BLOOM-FILTER", "#ETHEREUM", "#SEARCH"],
        "answer": "A Bloom Filter is a space-efficient probabilistic data structure used to test whether an element is a member of a set. It can return **False Positives** (might say it's there when it's not) but never **False Negatives** (if it says it's not there, it's definitely not).\n\nEthereum block headers contain a logs bloom filter. When a dApp searches for a specific event (e.g., a transfer event from a specific contract), it can check the bloom filter in the block headers first. If the filter says \"No\", the node skips searching that block entirely, drastically speeding up event logs lookups.",
        "diagram": "graph TD\n    Search[Search for Event X] --> Header[Check Block Header Bloom Filter]\n    Header -->|No| Skip[Skip Block - Definitely not here]\n    Header -->|Yes| Scan[Scan Block Data - Might be here]\n    Scan -->|Found| Return[Return Event]\n    Scan -->|Not Found| Next[False Positive - Continue]"
    },
    {
        "id": "web3-26",
        "question": "What is Maximal Extractable Value (MEV)?",
        "difficulty": "Hard",
        "level": "advanced",
        "tags": ["#MEV", "#DEFI", "#ETHEREUM"],
        "answer": "Maximal Extractable Value (MEV) refers to the maximum value that can be extracted from block production in excess of the standard block reward and gas fees by including, excluding, and reordering transactions in a block.\n\nOriginally called \"Miner Extractable Value\", it is now relevant to validators in PoS. Common MEV strategies include:\n1. **Front-running**: Seeing a large buy order in the mempool and placing a buy order before it to sell after the price goes up.\n2. **Sandwich Attacks**: Combination of front-running and back-running.\n3. **Arbitrage**: Exploiting price differences between DEXes.\n\nMEV can lead to network congestion and unfair user experiences.",
        "diagram": "graph TD\n    Mempool[Public Mempool] -->|Tx A: Buy 100 ETH| MEV_Bot[MEV Bot]\n    MEV_Bot -->|Tx B: Buy 10 ETH with high gas| Block[Block]\n    Mempool -->|Tx A| Block\n    MEV_Bot -->|Tx C: Sell 10 ETH| Block\n    note[Transactions ordered: B, A, C]"
    },
    {
        "id": "web3-27",
        "question": "How do Upgradeable Smart Contracts work using Proxy Patterns?",
        "difficulty": "Hard",
        "level": "advanced",
        "tags": ["#SOLIDITY", "#PROXIES", "#UPGRADEABILITY"],
        "answer": "By default, smart contracts are immutable. To allow upgrades, developers use the **Proxy Pattern**.\n\nThere are two contracts:\n1. **Proxy Contract**: Holds the state (storage) and the funds. Users interact with this contract directly. It delegates all calls to the implementation contract using `delegatecall`.\n2. **Implementation Contract**: Contains the logic/code. It does not hold state.\n\nTo upgrade, the owner points the Proxy contract to a new Implementation contract address. The storage remains in the proxy, so data is preserved.",
        "diagram": "graph TD\n    User -->|Call function| Proxy[Proxy Contract (Holds State)]\n    Proxy -->|delegatecall| Impl1[Implementation V1 (Logic)]\n    style Impl1 fill:#bbb,stroke:#333\n    Proxy -->|Upgraded delegatecall| Impl2[Implementation V2 (New Logic)]\n    style Impl2 fill:#dfd,stroke:#333"
    },
    {
        "id": "web3-28",
        "question": "Why are BLS Signatures used in Ethereum Proof of Stake?",
        "difficulty": "Hard",
        "level": "advanced",
        "tags": ["#CRYPTOGRAPHY", "#BLS", "#ETHEREUM"],
        "answer": "BLS (Boneh-Lynn-Shacham) signatures are cryptographic signatures that allow for **Signature Aggregation**. \n\nIn Ethereum PoS, thousands of validators need to sign off on a block quickly. Traditional ECDSA signatures would take up too much space in a block and take too long to verify individually.\n\nBLS allows a network to take thousands of signatures from different validators and combine them into a **single aggregated signature** that can be verified in a single operation, massively reducing block size and verification time.",
        "diagram": "graph TD\n    Val1[Validator 1 Sig] --> Aggregator[Aggregator]\n    Val2[Validator 2 Sig] --> Aggregator\n    Val3[Validator 3 Sig] --> Aggregator\n    Aggregator -->|Combine| SingleSig[Single Aggregated Signature]\n    SingleSig -->|Fast Verify| Block[Block Header]"
    },
    {
        "id": "web3-29",
        "question": "Compare Directed Acyclic Graphs (DAG) and Blockchains.",
        "difficulty": "Medium",
        "level": "advanced",
        "tags": ["#DAG", "#ARCHITECTURE", "#CONSENSUS"],
        "answer": "Both are distributed ledger technologies but have different structures.\n\n**Blockchain**:\n- Transactions are grouped into blocks.\n- Blocks are linked sequentially in a single chain.\n- Higher latency because transactions wait for block confirmation.\n- Examples: Bitcoin, Ethereum.\n\n**DAG**:\n- Transactions are linked directly to each other without blocks.\n- Each new transaction must verify a certain number of previous transactions.\n- No miners or blocks; high throughput and low fees.\n- Examples: IOTA, Fantom.",
        "diagram": "graph TD\n    subgraph \"Blockchain\"\n        B1[Block 1] --> B2[Block 2] --> B3[Block 3]\n    end\n    subgraph \"DAG\"\n        T1[Tx 1] --> T3[Tx 3]\n        T2[Tx 2] --> T3\n        T3 --> T4[Tx 4]\n        T3 --> T5[Tx 5]\n    end"
    },
    {
        "id": "web3-30",
        "question": "How does IPFS provide decentralized storage using Content Addressing?",
        "difficulty": "Medium",
        "level": "basic",
        "tags": ["#IPFS", "#STORAGE", "#DECENTRALIZED"],
        "answer": "In traditional Web2, files are located by their URL (Location Addressing), e.g., `server.com/image.jpg`. If the server goes down, the file is lost.\n\nIn **IPFS (InterPlanetary File System)**, files are located by **Content Addressing**. When a file is uploaded, it is hashed, and the hash becomes its unique identifier (CID - Content Identifier). \n\nAnyone hosting the file can serve it to you. You request the file by its hash, and the network finds nodes holding that hash. This ensures data integrity because if the file content changes, the hash changes.",
        "diagram": "graph TD\n    subgraph \"Location Addressing (Web2)\"\n        URL[http://mysite.com/cat.jpg] --> Server[Specific Server]\n    end\n    subgraph \"Content Addressing (IPFS)\"\n        CID[QmXoypizjW3WknFiJnKLwHCnL72vedxjQkDDP1mXWo6uco] --> Network[IPFS Swarm]\n        Network --> Node1[Node A]\n        Network --> Node2[Node B]\n    end"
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
        for new_q in batch2_3:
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
