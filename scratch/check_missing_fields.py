import json

file_path = r"c:\projects\roadmap\src\data\roadmap-data.json"

with open(file_path, 'r', encoding='utf-8') as f:
    data = json.load(f)

missing_count = 0
for domain in data:
    name = domain.get('name')
    vault = domain.get('interviewVault', [])
    for q in vault:
        qid = q.get('id')
        missing = []
        if 'difficulty' not in q:
            missing.append('difficulty')
        if 'level' not in q:
            missing.append('level')
        if 'tags' not in q:
            missing.append('tags')
        
        if missing:
            print(f"Domain '{name}', Question '{qid}' is missing: {', '.join(missing)}")
            missing_count += 1

print(f"Total questions with missing fields: {missing_count}")
