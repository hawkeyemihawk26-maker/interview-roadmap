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

target_ids = ['web3-8', 'web3-22', 'web3-27', 'web3-67']

for q in vault:
    if q.get('id') in target_ids:
        print(f"ID: {q.get('id')}")
        print(f"Diagram:\n{q.get('diagram')}")
        print("-" * 40)
