import json
import os

file_path = r"c:\projects\roadmap\src\data\roadmap-data.json"

if not os.path.exists(file_path):
    print(f"File not found: {file_path}")
    exit(1)

with open(file_path, 'r', encoding='utf-8') as f:
    data = json.load(f)

found = False
for domain in data:
    if domain.get('slug') == 'web3-blockchain':
        found = True
        questions = domain.get('questions', [])
        interview_vault = domain.get('interviewVault', [])
        
        print(f"Before fix:")
        print(f"questions length: {len(questions)}")
        print(f"interviewVault length: {len(interview_vault)}")
        
        if questions and not interview_vault:
            domain['interviewVault'] = questions
            # Keep questions key or delete it? Let's delete it to be clean if it's not used.
            del domain['questions']
            print("Moved questions to interviewVault.")
        elif questions and interview_vault:
            print("Both keys have data. Not sure what to do. Skipping.")
        else:
            print("No questions found in 'questions' key.")
        break

if found:
    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print("File saved successfully.")
else:
    print("Domain 'web3-blockchain' not found.")
