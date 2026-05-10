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

updated_count = 0
for q in vault:
    diagram = q.get('diagram')
    if diagram:
        diagram_md = f"\n\n### Architecture\n\n```mermaid\n{diagram}\n```"
        # Check if already appended to avoid duplicates
        if diagram_md not in q['answer']:
            q['answer'] += diagram_md
            updated_count += 1

print(f"Updated {updated_count} questions by moving diagrams to answer.")

with open(file_path, 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

print("File saved.")
