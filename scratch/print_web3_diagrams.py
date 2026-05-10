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

vault = web3_domain.get('interviewVault', [])

for i in range(min(5, len(vault))):
    q = vault[i]
    print(f"ID: {q.get('id')}")
    print(f"Diagram:\n{q.get('diagram')}")
    print("-" * 40)
