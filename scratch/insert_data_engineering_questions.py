import json
import os

scratch_file = r"c:\projects\roadmap\scratch\data_engineering_100.json"
main_file = r"c:\projects\roadmap\src\data\roadmap-data.json"

if not os.path.exists(scratch_file):
    print(f"Error: Scratch file not found at {scratch_file}")
    exit(1)

if not os.path.exists(main_file):
    print(f"Error: Main file not found at {main_file}")
    exit(1)

with open(scratch_file, 'r', encoding='utf-8') as f:
    questions = json.load(f)

with open(main_file, 'r', encoding='utf-8') as f:
    data = json.load(f)

found = False
for item in data:
    if item.get('id') == 'data-engineering':
        item['interviewVault'] = questions
        found = True
        break

if not found:
    print("Error: Data Engineering section not found in main file.")
    exit(1)

with open(main_file, 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

print(f"Successfully inserted {len(questions)} questions into Data Engineering section of {main_file}")
