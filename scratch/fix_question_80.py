import json
import os

main_file = r"c:\projects\roadmap\src\data\roadmap-data.json"

if not os.path.exists(main_file):
    print(f"Error: Main file not found at {main_file}")
    exit(1)

with open(main_file, 'r', encoding='utf-8') as f:
    data = json.load(f)

fixed = False
for item in data:
    if item.get('id') == 'data-engineering':
        questions = item.get('interviewVault', [])
        for q in questions:
            if q.get('id') == 'data-engineering-80':
                q['difficulty'] = 'Medium'
                q['tags'] = ['Data Engineering']
                fixed = True
                print("Found and fixed question data-engineering-80.")
                break
        if fixed:
            break

if not fixed:
    print("Error: Question data-engineering-80 not found.")
    exit(1)

with open(main_file, 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

print("File updated successfully.")
