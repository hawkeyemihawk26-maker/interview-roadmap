import json
import os

files = [
    r"c:\projects\roadmap\src\data\roadmap-data.json",
    r"c:\projects\roadmap\src\data\roadmap-data-with-levels.json"
]

for file_path in files:
    print(f"\nAnalyzing file: {file_path}")
    if not os.path.exists(file_path):
        print("File does not exist.")
        continue
        
    with open(file_path, 'r', encoding='utf-8') as f:
        try:
            data = json.load(f)
            print(f"Total domains: {len(data)}")
            for item in data:
                print(f"ID: {item.get('id')}, Name: {item.get('name')}, Questions: {len(item.get('interviewVault', []))}")
        except Exception as e:
            print(f"Error parsing JSON: {e}")
