import json

file_path = r"c:\projects\roadmap\src\data\roadmap-data.json"

with open(file_path, 'r', encoding='utf-8') as f:
    data = json.load(f)

web3_domain = None
for domain in data:
    if domain.get('id') == 'web3':
        web3_domain = domain
        break

vault = web3_domain.get('interviewVault', [])

# Define fixes
fixes = {
    'web3-15': {
        'old': """graph TD
    Target[Target Contract] -->|1. Call with Eth| Attacker[Attacker Contract]
    Attacker -->|2. fallback() calls withdraw()| Target
    Target -->|3. Checks balance (still >0)| Attacker
    Target -->|4. Sends Eth again| Attacker
    style Attacker fill:#f9f,stroke:#333,stroke-width:2px""",
        'new': """graph TD
    Target[Target Contract] -->|"1. Call with Eth"| Attacker[Attacker Contract]
    Attacker -->|"2. fallback() calls withdraw()"| Target
    Target -->|"3. Checks balance (still >0)"| Attacker
    Target -->|"4. Sends Eth again"| Attacker
    style Attacker fill:#f9f,stroke:#333,stroke-width:2px"""
    },
    'web3-17': {
        'old': """graph TD
    subgraph "ERC-20 (Fungible)"
        TokenA[Token 1] === TokenB[Token 2]
    end
    subgraph "ERC-721 (Non-Fungible)"
        NFT1[NFT #1] !== NFT2[NFT #2]
    end
    subgraph "ERC-1155 (Multi-Token)"
        Contract --> Gold[Gold - Fungible]
        Contract --> Sword[Sword #1 - NFT]
        Contract --> Shield[Shield #2 - NFT]
    end""",
        'new': """graph TD
    subgraph "ERC-20 (Fungible)"
        TokenA[Token 1] === TokenB[Token 2]
    end
    subgraph "ERC-721 (Non-Fungible)"
        NFT1["NFT #1"] -.- NFT2["NFT #2"]
    end
    subgraph "ERC-1155 (Multi-Token)"
        Contract --> Gold[Gold - Fungible]
        Contract --> Sword["Sword #1 - NFT"]
        Contract --> Shield["Shield #2 - NFT"]
    end"""
    },
    'web3-46': {
        'old': """graph TD
    subgraph Monolithic
    M_Exec[Execution] + M_Cons[Consensus] + M_DA[Data Availability]
    end
    subgraph Modular
    Rollup[Rollup - Execution] --> Ethereum[Ethereum - Settlement/Consensus]
    Rollup --> Celestia[Celestia - Data Availability]
    end
    style Monolithic fill:#f9f,stroke:#333
    style Modular fill:#bbf,stroke:#333""",
        'new': """graph TD
    subgraph Monolithic
    M_Exec[Execution]
    M_Cons[Consensus]
    M_DA[Data Availability]
    end
    subgraph Modular
    Rollup[Rollup - Execution] --> Ethereum[Ethereum - Settlement/Consensus]
    Rollup --> Celestia[Celestia - Data Availability]
    end
    style Monolithic fill:#f9f,stroke:#333
    style Modular fill:#bbf,stroke:#333"""
    },
    'web3-55': {
        'old': """graph TD
    subgraph Multi-Sig (On-Chain)
    Key1[Key 1] & Key2[Key 2] & Key3[Key 3] -->|Send Signatures| SC[Smart Contract]
    SC -->|Verify & Execute| Tx1[Transaction]
    end
    subgraph MPC (Off-Chain)
    Share1[Share 1] & Share2[Share 2] & Share3[Share 3] -->|Compute Off-Chain| SingleKey[Single Signature]
    SingleKey -->|Execute| Tx2[Standard Transaction]
    end
    style SC fill:#f9f,stroke:#333
    style SingleKey fill:#9f9,stroke:#333""",
        'new': """graph TD
    subgraph MS["Multi-Sig (On-Chain)"]
    Key1[Key 1] & Key2[Key 2] & Key3[Key 3] -->|Send Signatures| SC[Smart Contract]
    SC -->|Verify & Execute| Tx1[Transaction]
    end
    subgraph MPC["MPC (Off-Chain)"]
    Share1[Share 1] & Share2[Share 2] & Share3[Share 3] -->|Compute Off-Chain| SingleKey[Single Signature]
    SingleKey -->|Execute| Tx2[Standard Transaction]
    end
    style SC fill:#f9f,stroke:#333
    style SingleKey fill:#9f9,stroke:#333"""
    },
    'web3-56': {
        'old': """graph TD
    Style USDC fill:#bbf,stroke:#333
    Style DAI fill:#ff9,stroke:#333
    Style UST fill:#f99,stroke:#333
    
    USDC[Fiat-Backed: USDC] -->|Regulated| Banks[Off-chain Bank Reserves]
    DAI[Over-Collateralized: DAI] -->|Smart Contracts| Crypto[On-chain Crypto Vaults]
    UST[Algorithmic: UST] -->|Algorithm| LUNA[Burn/Mint Mechanics]""",
        'new': """graph TD
    style USDC fill:#bbf,stroke:#333
    style DAI fill:#ff9,stroke:#333
    style UST fill:#f99,stroke:#333
    
    USDC[Fiat-Backed: USDC] -->|Regulated| Banks[Off-chain Bank Reserves]
    DAI[Over-Collateralized: DAI] -->|Smart Contracts| Crypto[On-chain Crypto Vaults]
    UST[Algorithmic: UST] -->|Algorithm| LUNA[Burn/Mint Mechanics]"""
    },
    'web3-67': {
        'old': """graph TD
    User[User] -->|Calls| Proxy[Proxy Contract (State)]
    Proxy -->|delegatecall| V1["Implementation V1 (Logic)"]
    Admin[Admin] -->|Upgrade| Proxy
    Proxy -->|delegatecall| V2["Implementation V2 (New Logic)"]
    style Proxy fill:#bbf,stroke:#333""",
        'new': """graph TD
    User[User] -->|Calls| Proxy["Proxy Contract (State)"]
    Proxy -->|delegatecall| V1["Implementation V1 (Logic)"]
    Admin[Admin] -->|Upgrade| Proxy
    Proxy -->|delegatecall| V2["Implementation V2 (New Logic)"]
    style Proxy fill:#bbf,stroke:#333"""
    },
    'web3-78': {
        'old': """graph TD
    subgraph Centralized
    API[Single API] -->|Feeds| Node1[Single Node] -->|Push| SC1[Smart Contract]
    end
    subgraph Decentralized (Chainlink)
    Sources[Multiple APIs] --> Nodes[Network of Nodes] -->|Aggregate| SC2[Smart Contract]
    end
    style SC1 fill:#f99,stroke:#333
    style SC2 fill:#9f9,stroke:#333""",
        'new': """graph TD
    subgraph Centralized
    API[Single API] -->|Feeds| Node1[Single Node] -->|Push| SC1[Smart Contract]
    end
    subgraph DC["Decentralized (Chainlink)"]
    Sources[Multiple APIs] --> Nodes[Network of Nodes] -->|Aggregate| SC2[Smart Contract]
    end
    style SC1 fill:#f99,stroke:#333
    style SC2 fill:#9f9,stroke:#333"""
    }
}

updated_count = 0
for q in vault:
    q_id = q.get('id')
    if q_id in fixes:
        old_diag = fixes[q_id]['old'].strip()
        new_diag = fixes[q_id]['new'].strip()
        
        # Update diagram field
        q['diagram'] = new_diag
        
        # Update answer field
        answer = q.get('answer', '')
        if old_diag in answer:
            q['answer'] = answer.replace(old_diag, new_diag)
            print(f"Updated answer for {q_id}")
        else:
            print(f"Warning: Old diagram not found in answer for {q_id}")
            # Fallback: try to replace lines if full block fails
            # But let's assume it matches for now as they are copy-pasted from the print output.
            
        updated_count += 1

# Save the file
with open(file_path, 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

print(f"Saved changes to {file_path}. Updated {updated_count} questions.")
