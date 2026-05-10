import json
import os

roadmap_path = r"c:\projects\roadmap\src\data\roadmap-data.json"
batch_path = r"c:\projects\roadmap\scratch\cybersecurity_batch_14.json"

if not os.path.exists(batch_path):
    print(f"Error: {batch_path} does not exist.")
    exit(1)

with open(roadmap_path, 'r', encoding='utf-8') as f:
    roadmap_data = json.load(f)

with open(batch_path, 'r', encoding='utf-8') as f:
    new_questions = json.load(f)

found = False
for domain in roadmap_data:
    if domain.get('id') == 'cybersecurity':
        if 'interviewVault' not in domain:
            domain['interviewVault'] = []
        domain['interviewVault'].extend(new_questions)
        print(f"Added {len(new_questions)} questions to cybersecurity.")
        found = True
        break

if not found:
    print("Error: cybersecurity domain not found in roadmap-data.json")
    exit(1)

with open(roadmap_path, 'w', encoding='utf-8') as f:
    json.dump(roadmap_data, f, indent=2, ensure_ascii=False)

print("Successfully updated roadmap-data.json")
