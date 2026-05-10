import json

file_path = r'c:\projects\roadmap\src\data\roadmap-data.json'

with open(file_path, 'r', encoding='utf8') as f:
    data = json.load(f)

for domain in data:
    if domain.get('slug') == 'web3-blockchain':
        questions = domain.get('questions', [])
        print(f"Domain: {domain.get('name')}")
        print(f"Current Questions: {len(questions)}")
        if questions:
            print(f"Last Question ID: {questions[-1].get('id')}")
        break
else:
    print("Domain web3-blockchain not found.")
