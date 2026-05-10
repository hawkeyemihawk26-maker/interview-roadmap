import json
import os

main_file = r"c:\projects\roadmap\src\data\roadmap-data.json"

if not os.path.exists(main_file):
    print(f"Error: Main file not found at {main_file}")
    exit(1)

with open(main_file, 'r', encoding='utf-8') as f:
    data = json.load(f)

for item in data:
    if item.get('id') == 'data-engineering':
        questions = item.get('interviewVault', [])
        print(f"Found {len(questions)} questions in Data Engineering.")
        for i, q in enumerate(questions):
            missing = []
            if 'id' not in q: missing.append('id')
            if 'question' not in q: missing.append('question')
            if 'answer' not in q: missing.append('answer')
            if 'difficulty' not in q: missing.append('difficulty')
            if 'tags' not in q: missing.append('tags')
            
            if missing:
                print(f"Question {i} (ID: {q.get('id', 'N/A')}): Missing fields: {missing}")
            
            if 'tags' in q and not isinstance(q['tags'], list):
                print(f"Question {i} (ID: {q.get('id', 'N/A')}): 'tags' is not a list.")
                
print("Validation complete.")
