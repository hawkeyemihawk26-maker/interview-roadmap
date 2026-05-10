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
    qid = q.get('id')
    if qid and qid.startswith('web3-'):
        try:
            num = int(qid.split('-')[1])
            if 81 <= num <= 100:
                if 'difficulty' not in q:
                    q['difficulty'] = "Hard"
                if 'level' not in q:
                    q['level'] = "advanced"
                if 'tags' not in q:
                    q['tags'] = ["#Web3", "#Blockchain"]
                updated_count += 1
        except ValueError:
            continue

print(f"Updated {updated_count} questions.")

with open(file_path, 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

print("File saved.")
