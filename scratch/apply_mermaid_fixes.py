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
    'web3-8': {
        'old': """graph TD
    subgraph "Block Structure"
        subgraph "Block Header (Metadata)"
            H1[Prev Hash]
            H2[Merkle Root]
            H3[Timestamp]
            H4[Nonce]
        end
        subgraph "Block Body (Transactions)"
            T1[Tx 1: A -> B]
            T2[Tx 2: C -> D]
            T3[Tx 3: E -> F]
        end
    end
    H2 -.->|Summarizes| Block Body""",
        'new': """graph TD
    subgraph BS["Block Structure"]
        subgraph BH["Block Header (Metadata)"]
            H1[Prev Hash]
            H2[Merkle Root]
            H3[Timestamp]
            H4[Nonce]
        end
        subgraph BB["Block Body (Transactions)"]
            T1["Tx 1: A -> B"]
            T2["Tx 2: C -> D"]
            T3["Tx 3: E -> F"]
        end
    end
    H2 -.->|Summarizes| BB"""
    },
    'web3-22': {
        'old': """graph TD
    Blockchain[Blockchain Blocks] -->|Events| Subgraph[The Graph Subgraph]
    Subgraph -->|Index & Store| DB[(Database)]
    dApp[Frontend/App] -->|GraphQL Query| DB
    DB -->|Fast Response| dApp""",
        'new': """graph TD
    Blockchain[Blockchain Blocks] -->|Events| Subgraph[The Graph Subgraph]
    Subgraph -->|Index & Store| DB[("Database")]
    dApp[Frontend/App] -->|GraphQL Query| DB
    DB -->|Fast Response| dApp"""
    },
    'web3-27': {
        'old': """graph TD
    User -->|Call function| Proxy[Proxy Contract (Holds State)]
    Proxy -->|delegatecall| Impl1[Implementation V1 (Logic)]
    style Impl1 fill:#bbb,stroke:#333
    Proxy -->|Upgraded delegatecall| Impl2[Implementation V2 (New Logic)]
    style Impl2 fill:#dfd,stroke:#333""",
        'new': """graph TD
    User -->|Call function| Proxy["Proxy Contract (Holds State)"]
    Proxy -->|delegatecall| Impl1["Implementation V1 (Logic)"]
    style Impl1 fill:#bbb,stroke:#333
    Proxy -->|Upgraded delegatecall| Impl2["Implementation V2 (New Logic)"]
    style Impl2 fill:#dfd,stroke:#333"""
    },
    'web3-67': {
        'old': """graph TD
    User[User] -->|Calls| Proxy[Proxy Contract (State)]
    Proxy -->|delegatecall| V1[Implementation V1 (Logic)]
    Admin[Admin] -->|Upgrade| Proxy
    Proxy -->|delegatecall| V2[Implementation V2 (New Logic)]
    style Proxy fill:#bbf,stroke:#333""",
        'new': """graph TD
    User[User] -->|Calls| Proxy[Proxy Contract (State)]
    Proxy -->|delegatecall| V1["Implementation V1 (Logic)"]
    Admin[Admin] -->|Upgrade| Proxy
    Proxy -->|delegatecall| V2["Implementation V2 (New Logic)"]
    style Proxy fill:#bbf,stroke:#333"""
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
            # Try to find it with different whitespace or just append it if missing?
            # Let's see if we can just replace the lines that matter
            lines_old = old_diag.split('\n')
            lines_new = new_diag.split('\n')
            # If the exact block isn't found, we might have whitespace differences
            # Let's try to replace line by line if full block fail
            # But usually it should match if it was appended by a script.
            
        updated_count += 1

# Save the file
with open(file_path, 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

print(f"Saved changes to {file_path}. Updated {updated_count} questions.")
