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

for q in vault:
    if q.get('id') == 'web3-22':
        old_diag = q['diagram']
        new_diag = old_diag.replace('DB[("Database")]', 'DB["Database"]')
        
        q['diagram'] = new_diag
        
        answer = q.get('answer', '')
        if old_diag in answer:
            q['answer'] = answer.replace(old_diag, new_diag)
            print("Updated answer for web3-22")
        else:
            print("Warning: Old diagram not found in answer for web3-22")
            # Fallback: replace just the string
            q['answer'] = answer.replace('DB[("Database")]', 'DB["Database"]')
            
        break

with open(file_path, 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

print("Saved changes for web3-22")
