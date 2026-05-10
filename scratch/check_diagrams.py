import json
import os

file_path = r"c:\projects\roadmap\src\data\roadmap-data.json"

if not os.path.exists(file_path):
    print(f"File not found: {file_path}")
    exit(1)

with open(file_path, 'r', encoding='utf-8') as f:
    data = json.load(f)

for domain in data:
    if domain.get('slug') == 'web3-blockchain':
        interview_vault = domain.get('interviewVault', [])
        print(f"Total questions: {len(interview_vault)}")
        for q in interview_vault:
            diagram = q.get('diagram')
            print(f"ID: {q.get('id')} | Has diagram: {bool(diagram)}")
            if diagram:
                print(f"Diagram snippet: {diagram[:50]}...")
        break
