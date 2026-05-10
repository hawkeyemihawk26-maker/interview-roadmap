import json

file_path = r"c:\projects\roadmap\src\data\roadmap-data.json"

with open(file_path, 'r', encoding='utf-8') as f:
    data = json.load(f)

# Find the web3 domain
web3_domain = None
for domain in data:
    if domain.get('id') == 'web3':
        web3_domain = domain
        break

if not web3_domain:
    print("Web3 domain not found")
    exit(1)

vault = web3_domain.get('interviewVault', [])

missing_diagrams = []
for q in vault:
    if 'diagram' not in q or not q['diagram']:
        missing_diagrams.append(q.get('id'))

print(f"Total questions in Web3: {len(vault)}")
print(f"Questions missing diagrams: {len(missing_diagrams)}")
print(f"IDs: {missing_diagrams}")
