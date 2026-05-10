import json
import os

questions_file = r"c:\projects\roadmap\scratch\devops_100_detailed.json"
main_file = r"c:\projects\roadmap\src\data\roadmap-data.json"

if not os.path.exists(questions_file):
    print(f"Error: Questions file not found at {questions_file}")
    exit(1)

if not os.path.exists(main_file):
    print(f"Error: Main file not found at {main_file}")
    exit(1)

with open(questions_file, 'r', encoding='utf-8') as f:
    questions = json.load(f)

with open(main_file, 'r', encoding='utf-8') as f:
    data = json.load(f)

inserted = False
for item in data:
    if item.get('id') == 'devops':
        item['interviewVault'] = questions
        inserted = True
        print(f"Successfully inserted {len(questions)} questions into DevOps section.")
        break

if not inserted:
    print("Error: DevOps section not found in main file.")
    exit(1)

with open(main_file, 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

print("File updated successfully.")
